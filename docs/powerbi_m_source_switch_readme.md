# README: Đổi Power BI M Source Sang PostgreSQL

README này hướng dẫn thay code M trong Power BI Desktop để chuyển các query hiện tại từ SharePoint/Excel sang PostgreSQL view trong schema `pbi`.

Phạm vi của tài liệu này:

- Không sửa PBIX tự động.
- Không sửa DAX measure.
- Không xóa query cũ.
- Không import thành bảng mới.
- Không sửa pipeline Python.
- Không sửa SQL migration.
- Không sửa file trong `Data/`.

Mục tiêu là mở từng query hiện có trong Power Query, vào **Advanced Editor**, thay toàn bộ code M bằng đoạn tương ứng bên dưới, giữ nguyên tên query/table cũ để không làm hỏng measure và relationship.

## 1. Nguyên tắc bắt buộc

- Luôn backup file PBIX trước khi sửa.
- Chỉ thao tác trên bản copy của PBIX.
- Không dùng **Get Data** để import bảng PostgreSQL thành table mới.
- Không xóa query cũ.
- Không xóa table trong model.
- Không rename table trong Power BI.
- Không rename column trong Power BI.
- Không xóa measure.
- Không xóa relationship.
- Không xóa calculated column vội khi gặp lỗi trùng tên cột.
- Giữ Import mode trước, chưa chuyển DirectQuery.
- Làm theo từng nhóm nhỏ.
- Sau mỗi nhóm, bấm **Close & Apply**.
- Nếu apply thành công, **Save** file PBIX ngay.
- Sau đó mới sang nhóm tiếp theo.

## 2. PostgreSQL connection

M code dùng connection sau:

```powerquery
PostgreSQL.Database(
    "localhost:5433",
    "pbi_test",
    [CreateNavigationProperties = false]
)
```

Thông tin kết nối:

- Server: `localhost:5433`
- Database: `pbi_test`
- Schema: `pbi`
- User: `pbi_user`
- Password: lấy từ file `.env`, không ghi password thật vào tài liệu, report, screenshot hoặc chat.

## 3. Trình tự thao tác trong Power BI Desktop

1. Backup file PBIX.
2. Mở Power BI Desktop bằng bản copy.
3. Vào **Transform data**.
4. Chọn từng query hiện có.
5. Mở **Advanced Editor**.
6. Thay toàn bộ code M bằng đoạn code tương ứng trong README này.
7. Bấm **Done**.
8. Làm hết một nhóm nhỏ.
9. Bấm **Close & Apply**.
10. Nếu Apply thành công thì **Save** ngay.
11. Kiểm tra visual/relationship chính.
12. Sang nhóm tiếp theo.

## 4. Nhóm query cần thay source

### Nhóm 1: Dimension / Mapping / Access

- `Dim_FRBI_Mapping`
- `Dim_PnLBBU_Mapping`
- `Dim_BU`
- `Dim_Center`
- `AccessCode`
- `AccessMap`

### Nhóm 2: Fact chính

- `Fact_Revenue`
- `Fact_Expense`
- `Fact_Headcount`
- `Raw_Data_Revenue`

### Nhóm 3: Finance combine

- `FRBI_Finance`
- `PnLBBU_Finance`

### Nhóm 4: Plan / Historical

- `Data_Plan`
- `Data_Y25`
- `Data_Plan_2026_Summary`

## 5. Bảng không thay M code

Không thay M code, không import duplicate từ PostgreSQL, không xóa, không đổi source cho các bảng sau:

- `Dim_Date`
- `Dim_BU_Extended`
- `AccessMap_PNL_BU_DETAIL`
- `PnLBBUD Columns`

Lý do: đây là DAX calculated table trong Power BI hiện tại. PostgreSQL có view fallback/test tương ứng, nhưng không import duplicate mặc định vì có thể làm lệch relationship, measure hoặc tạo bảng trùng tên.

## 6. Lưu ý về cột calculated column bị trùng

Một số bảng mapping/dimension hiện đã có calculated column trong Power BI. PostgreSQL view cũng có cột tương ứng để validate pipeline, nhưng khi thay source trong Power BI, cần remove cột đó ở M để tránh lỗi trùng tên.

Bảng đặc biệt:

- `Dim_FRBI_Mapping`: remove `join_key`
- `Dim_PnLBBU_Mapping`: remove `join_key`
- `Dim_BU`: remove `BU_Key`

Quan trọng:

- Không remove `join_key` ở `FRBI_Finance`.
- Không remove `join_key` ở `PnLBBU_Finance`.
- `join_key` trong hai bảng finance là cột fact dùng để nối với mapping.

Nếu Power BI báo lỗi:

```text
The name 'xxx' is already used for a column on table 'YYY'. Choose a different name.
```

Không xóa measure, không xóa relationship, không xóa calculated column vội. Kiểm tra bảng `YYY`; nếu `xxx` là calculated column cũ trong Power BI và PostgreSQL source cũng trả cột này, thêm bước:

```powerquery
RemovedCalculatedColumns =
    Table.RemoveColumns(
        Data,
        {"xxx"},
        MissingField.Ignore
    )
```

Các lỗi đã gặp thực tế và cách xử lý chính thức:

- `Dim_FRBI_Mapping` bị trùng `join_key`: dùng M code đặc biệt bên dưới.
- `Dim_PnLBBU_Mapping` bị trùng `join_key`: dùng M code đặc biệt bên dưới.
- `Dim_BU` bị trùng `BU_Key`: dùng M code đặc biệt bên dưới.

## 7. M code cho từng query

### 7.1. Dim_FRBI_Mapping

Do Power BI model hiện tại đã có calculated column `join_key`, PostgreSQL source phải remove cột `join_key`.

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Dim_FRBI_Mapping"]}[Data],
    RemovedCalculatedColumns =
        Table.RemoveColumns(
            Data,
            {"join_key"},
            MissingField.Ignore
        )
in
    RemovedCalculatedColumns
```

### 7.2. Dim_PnLBBU_Mapping

Do Power BI model hiện tại đã có calculated column `join_key`, PostgreSQL source phải remove cột `join_key`.

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Dim_PnLBBU_Mapping"]}[Data],
    RemovedCalculatedColumns =
        Table.RemoveColumns(
            Data,
            {"join_key"},
            MissingField.Ignore
        )
in
    RemovedCalculatedColumns
```

### 7.3. Dim_BU

Do Power BI model hiện tại đã có calculated column `BU_Key`, PostgreSQL source phải remove cột `BU_Key`.

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Dim_BU"]}[Data],
    RemovedCalculatedColumns =
        Table.RemoveColumns(
            Data,
            {"BU_Key"},
            MissingField.Ignore
        )
in
    RemovedCalculatedColumns
```

### 7.4. Dim_Center

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Dim_Center"]}[Data]
in
    Data
```

### 7.5. AccessCode

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "AccessCode"]}[Data]
in
    Data
```

### 7.6. AccessMap

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "AccessMap"]}[Data]
in
    Data
```

### 7.7. Fact_Revenue

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Fact_Revenue"]}[Data]
in
    Data
```

### 7.8. Fact_Expense

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Fact_Expense"]}[Data]
in
    Data
```

### 7.9. Fact_Headcount

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Fact_Headcount"]}[Data]
in
    Data
```

### 7.10. Raw_Data_Revenue

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Raw_Data_Revenue"]}[Data]
in
    Data
```

### 7.11. FRBI_Finance

Quan trọng: không remove `join_key` ở bảng này. `join_key` là cột nguồn dùng relationship với `Dim_FRBI_Mapping`.

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "FRBI_Finance"]}[Data]
in
    Data
```

### 7.12. PnLBBU_Finance

Quan trọng: không remove `join_key` ở bảng này. `join_key` là cột nguồn dùng relationship với `Dim_PnLBBU_Mapping`.

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "PnLBBU_Finance"]}[Data]
in
    Data
```

### 7.13. Data_Plan

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Data_Plan"]}[Data]
in
    Data
```

### 7.14. Data_Y25

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Data_Y25"]}[Data]
in
    Data
```

### 7.15. Data_Plan_2026_Summary

```powerquery
let
    Source =
        PostgreSQL.Database(
            "localhost:5433",
            "pbi_test",
            [CreateNavigationProperties = false]
        ),
    Data =
        Source{[Schema = "pbi", Item = "Data_Plan_2026_Summary"]}[Data]
in
    Data
```

## 8. Validation sau khi nạp xong

Tạo các measure test tạm trong Power BI để kiểm tra số.

```DAX
Test Revenue Rows = COUNTROWS(Fact_Revenue)
```

```DAX
Test Expense Rows = COUNTROWS(Fact_Expense)
```

```DAX
Test HC Rows = COUNTROWS(Fact_Headcount)
```

```DAX
Test FRBI Rows = COUNTROWS(FRBI_Finance)
```

```DAX
Test PnLBBU Rows = COUNTROWS(PnLBBU_Finance)
```

Kỳ vọng:

```text
Fact_Revenue      = 65
Fact_Expense      = 10337
Fact_Headcount    = 560
FRBI_Finance      = 10927
PnLBBU_Finance    = 10927
```

Tạo tiếp các measure tổng:

```DAX
Test Revenue Total = SUM(Fact_Revenue[Revenue])
```

```DAX
Test Debit Total = SUM(Fact_Expense[Phát sinh Nợ])
```

```DAX
Test Credit Total = SUM(Fact_Expense[Phát sinh Có])
```

```DAX
Test MM Total = SUM(Fact_Headcount[MM])
```

Kỳ vọng:

```text
Revenue = 88886
Debit   = 102934043143
Credit  = 3244222371
MM      = 687
```

## 9. Kiểm tra relationship trong Model view

Kiểm tra các relationship chính:

```text
Fact_Revenue[BU]              -> Dim_BU[BU]
Fact_Expense[BU]              -> Dim_BU[BU]
Fact_Headcount[BU]            -> Dim_BU[BU]
FRBI_Finance[BU]              -> Dim_BU[BU]
PnLBBU_Finance[BU]            -> Dim_BU[BU]

Fact_Revenue[Report Date]     -> Dim_Date[Date]
Fact_Expense[Report Date]     -> Dim_Date[Date]
Fact_Headcount[Report Date]   -> Dim_Date[Date]
FRBI_Finance[Report Date]     -> Dim_Date[Date]
PnLBBU_Finance[Report Date]   -> Dim_Date[Date]

FRBI_Finance[join_key]        -> Dim_FRBI_Mapping[join_key]
PnLBBU_Finance[join_key]      -> Dim_PnLBBU_Mapping[join_key]
```

Nếu relationship bị mất, không xóa measure. Kiểm tra lại table name, column name và bước remove calculated column trong M.

## 10. Kiểm tra page/visual

Sau khi số gốc đúng, kiểm tra theo thứ tự:

1. Login/access page
2. FRBI page
3. PnL by BU page
4. PnL BU Detail page
5. BOD review / Data Plan page

Kiểm tra thêm:

- slicer BU
- slicer Date
- matrix PnL
- conditional formatting
- access/security visual
- visual dùng `FRBI_Finance`
- visual dùng `PnLBBU_Finance`

## 11. Troubleshooting

### 11.1. Lỗi trùng column name

Ví dụ:

```text
The name 'join_key' is already used for a column on table 'Dim_FRBI_Mapping'. Choose a different name.
```

Cách xử lý:

1. Không xóa measure.
2. Không xóa relationship.
3. Không xóa calculated column vội.
4. Kiểm tra bảng bị báo lỗi.
5. Nếu PostgreSQL source trả về cột trùng với calculated column cũ, remove cột đó trong M bằng `Table.RemoveColumns`.

Các lỗi thực tế đã gặp:

```text
Dim_FRBI_Mapping bị trùng join_key
Dim_PnLBBU_Mapping bị trùng join_key
Dim_BU bị trùng BU_Key
```

Cách xử lý chính thức là dùng đúng 3 đoạn M đặc biệt ở phần `Dim_FRBI_Mapping`, `Dim_PnLBBU_Mapping`, `Dim_BU`.

### 11.2. Sai credential PostgreSQL

Nếu Power BI không connect được PostgreSQL:

1. Kiểm tra Docker container:

```powershell
docker compose up -d
docker compose ps
docker exec pbi-postgres-test pg_isready -U pbi_user -d pbi_test
```

2. Trong Power BI, vào:

```text
File
-> Options and settings
-> Data source settings
-> chọn PostgreSQL localhost:5433
-> Clear Permissions
```

3. Connect lại bằng Database credential:

- Server: `localhost:5433`
- Database: `pbi_test`
- User: `pbi_user`
- Password: lấy từ file `.env`

Không ghi password thật vào notes hoặc screenshot.

### 11.3. Power BI bị treo khi Close & Apply

Kiểm tra PostgreSQL activity:

```powershell
docker exec -i pbi-postgres-test psql -U pbi_user -d pbi_test -c "select pid, state, wait_event_type, wait_event, now() - query_start as duration, left(query, 300) as query from pg_stat_activity where datname = 'pbi_test' order by query_start;"
```

Nếu PostgreSQL không có query active nhưng Power BI vẫn CPU tăng giảm, có thể Power BI đang xử lý model nội bộ.

Chỉ End Task nếu đủ các điều kiện:

- CPU gần 0
- Disk 0
- Network 0
- PostgreSQL không có query active
- Power BI Not Responding trong nhiều phút

### 11.4. Query vẫn còn SharePoint.Files hoặc Excel.Workbook

Sau khi thay M code, kiểm tra Advanced Editor. Nếu còn:

```text
SharePoint.Files
Excel.Workbook
```

thì query đó chưa được đổi source hoàn toàn. Thay lại toàn bộ code M bằng snippet PostgreSQL đúng query.

### 11.5. Lỡ import duplicate table

Nếu dùng **Get Data** và Power BI tạo bảng mới kiểu:

```text
Fact_Revenue (2)
Dim_BU (2)
```

đó là sai hướng.

Cách xử lý:

1. Undo nếu còn có thể.
2. Nếu không undo được, xóa bảng duplicate mới import.
3. Quay lại query gốc.
4. Vào Advanced Editor.
5. Thay code M trên query gốc.

Mục tiêu là giữ nguyên tên bảng cũ để measure và relationship không bị hỏng.

## 12. Query1

Hiện tại chưa có view `pbi."Query1"` trong PostgreSQL.

Không được thay `Query1` bằng `Raw_Data_Revenue`.

Lý do:

- `Query1` là dạng wide table từ sheet `Data Rev`.
- `Raw_Data_Revenue` là dạng long/unpivot.
- Hai bảng không tương đương về shape.

Cách xử lý:

- Nếu `Query1` không load vào model thì bỏ qua.
- Nếu `Query1` xuất hiện trong Model view/Data pane hoặc visual đang dùng nó, cần bổ sung pipeline/view riêng `pbi."Query1"` trước rồi mới thay M code.
- Không trỏ `Query1` sang view khác để chữa cháy.

## 13. Kết luận

Làm theo từng nhóm nhỏ, giữ nguyên query/table cũ, thay code trong Advanced Editor, Close & Apply, Save ngay nếu thành công. Chỉ dùng PostgreSQL view cho các query đã có mapping rõ ràng trong README này.
