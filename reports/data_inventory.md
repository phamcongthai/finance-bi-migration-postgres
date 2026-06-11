# Data Inventory

- Input directory: `Data`
- Excel files found: 10
- Financial report files: 5
- Warning count: 6
- Latest financial report: `Financial report YTD 2026.05 v0.2.xlsx`

## Files

### AccessCode.xlsx

- Size: 6260 bytes
- Type: unknown
- Sheets: AccessCode

#### Sheet: AccessCode

- Rows: 14
- Columns: 13
- Header row used: 1
- Columns:
  - `id` -> `id`
  - `AccessCode` -> `accesscode`
  - `isAdmin` -> `isadmin`
  - `isActive` -> `isactive`
  - `valid_from` -> `valid_from`
  - `valid_to` -> `valid_to`
  - `created_by_email` -> `created_by_email`
  - `CreatedAt` -> `createdat`
  - `revoked_at` -> `revoked_at`
  - `revoked_by_email` -> `revoked_by_email`
  - `Account` -> `account`
  - `UserEmail` -> `useremail`
  - `DisplayName` -> `displayname`
- Preview first 10 rows:

```text
id | AccessCode | isAdmin | isActive | valid_from | valid_to | created_by_email | CreatedAt | revoked_at | revoked_by_email | Account | UserEmail | DisplayName |  |  |  |  |  |  | 
1 | AC-VANDANG-001 | 1 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | van.dang | van.dang@savvycomsoftware.com | van.dang |  |  |  |  |  |  | 
2 | AC-VIETDINH-001 | 1 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | viet.dinh | viet.dinh@savvycomsoftware.com | viet.dinh |  |  |  |  |  |  | 
3 | AC-TUENGUYEN-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | tue.nguyen | tue.nguyen@savvycomsoftware.com | tue.nguyen |  |  |  |  |  |  | 
4 | AC-TONYNGUYEN-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | tony.nguyen | tony.nguyen@savvycomsoftware.com | tony.nguyen |  |  |  |  |  |  | 
5 | AC-DANNYNGUYEN-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | danny.nguyen | danny.nguyen@savvycomsoftware.com | danny.nguyen |  |  |  |  |  |  | 
6 | AC-NGOCHO-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | ngoc.ho | ngoc.ho@savvycomsoftware.com | ngoc.ho |  |  |  |  |  |  | 
7 | AC-HOANHA-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | hoan.ha | hoan.ha@savvycomsoftware.com | hoan.ha |  |  |  |  |  |  | 
9 | AC-THAOTP-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | thao.tp | thao.tp@savvycomsoftware.com | thao.tp |  |  |  |  |  |  | 
10 | AC-CHINGUYEN-001 | 0 | 1 | 6/2/2026 10:39:51 AM |  | migration | 6/2/2026 10:39:51 AM |  |  | chi.nguyen | chi.nguyen@savvycomsoftware.com | chi.nguyen |  |  |  |  |  |  | 
```

### AccessMap.xlsx

- Size: 6495 bytes
- Type: unknown
- Sheets: AccessMap

#### Sheet: AccessMap

- Rows: 41
- Columns: 6
- Header row used: 1
- Columns:
  - `id` -> `id`
  - `AccessCode` -> `accesscode`
  - `BU` -> `bu`
  - `IsActive` -> `isactive`
  - `created_at` -> `created_at`
  - `PageScope` -> `pagescope`
- Preview first 10 rows:

```text
id | AccessCode | BU | IsActive | created_at | PageScope |  |  |  |  |  |  |  |  |  |  |  |  |  | 
1 | AC-NGOCHO-001 | DHN | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2 | AC-HOANHA-001 | DDN | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
4 | AC-THAOTP-001 | MKT | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
5 | AC-CHINGUYEN-001 | ADM | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
6 | AC-CHINGUYEN-001 | IOD | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
7 | AC-THUYTRAN-001 | HRM | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
8 | AC-THUYTRAN-001 | TA | 1 | 6/2/2026 10:40:05 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
9 | AC-TUENGUYEN-001 | DHN | 1 | 6/2/2026 10:46:56 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
10 | AC-TUENGUYEN-001 | DDN | 1 | 6/2/2026 10:46:56 AM | PNL_BU_DETAIL, DATA_RAW |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

### Financial report YTD 2026.01 v1.1.xlsx

- Size: 440359 bytes
- Type: financial_report_ytd
- Sheets: Tổng hợp, FR by items.26, P&L by BU.26, P&L by BU Detail.26, P&L 01.26, Data exp, Data Rev, Data Plan, Data HC, Data Y25
- Report year: 2026
- Report month: 1
- Version: v1.1
- Warnings:
  - Financial report YTD 2026.01 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2

#### Sheet: Tổng hợp

- Rows: 54
- Columns: 15
- Header row used: 1
- Columns:
  - `Y.2026 REV (m.VND)` -> `y.2026 rev (m.vnd)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  | Y.2026 REV (m.VND) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actual REV month | 7397 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Plan REV month | 7771.15 | 7656.3099999999995 | 11414.7935 | 13667.279999999999 | 16450.28 | 18910.28 | 19190.78 | 20548.28 | 22600.78 | 22413.28 | 22568.28 | 22816.53 |  |  |  |  | 
 |  | % REV/plan Month | 0.9518539727067423 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Actutal REV YTD | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 | 7397 |  |  |  |  | 
 |  | Plan REV YTD | 7771.15 | 15427.46 | 26842.2535 | 40509.5335 | 56959.8135 | 75870.09349999999 | 95060.87349999999 | 115609.15349999999 | 138209.93349999998 | 160623.21349999998 | 183191.49349999998 | 206008.02349999998 |  |  |  |  | 
 |  | % REV/plan YTD | 0.9518539727067423 | 0.47946972476350613 | 0.2755729879385872 | 0.18259899240755267 | 0.12986348700035685 | 0.09749559620616523 | 0.07781329718162122 | 0.06398282295181758 | 0.05352003153955646 | 0.046051874064890384 | 0.040378512444411076 | 0.03590636847209983 |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 PnL | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actutal PnL month (software) | 0.8507666165732258 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: FR by items.26

- Rows: 77
- Columns: 18
- Header row used: 1
- Columns:
  - `Unit: Tr.VND` -> `unit: tr.vnd`
- Preview first 10 rows:

```text
Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
SAVVYCOM | YTD2026 | %/Rev | %/Exp | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  | 
Margin | 0.21579479488581985 |  |  | 0.21579479488581985 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Net Profit before tax | 1578.1073350000006 | 0.21334423888062737 |  | 1578.1073350000006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Revenue | 7397 | 1 |  | 7397 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
DHN | 6510 | 0.8800865215627958 |  | 6510 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
DDN | 304 | 0.041097742327970796 |  | 304 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
DDX | 499 |  |  | 499 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
BFSI | 0 |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
JSV | 84 | 0.0113559551169393 |  | 84 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU.26

- Rows: 92
- Columns: 19
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2026 | P&L | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.21334423888062723 |  |  |  | 0.21334423888062723 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Net Profit before tax | 1578.1073349999997 | 0.21334423888062723 |  |  | 1578.1073349999997 |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Expense/Revenue | 0.8476973969176694 |  |  |  | 0.8476973969176694 | - | - | - | - | - | - | - | - | - | - | - |  | 
 | Revenue | 7397 | 1 |  |  | 7397 |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Customer | 7313 | 0.9886440448830607 |  |  | 7313 |  |  |  |  |  |  |  |  |  |  |  |  | 
 | JSV | 84 | 0.0113559551169393 |  |  | 84 |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU Detail.26

- Rows: 92
- Columns: 412
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  | Total | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec | Jan
 | SAVVYCOM | Y2026 | %/Rev | %/Exp | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DDN | DDN
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery
 | Margin | 0.21334423888062726 |  |  | 0.4856780448540707 | 0.4856780448540707 | - | - | - | - | - | - | - | - | - | - | - | -0.035814421052631405 | -0.035814421052631405
 | Net profit before tax | 1578.107335 | 0.21334423888062726 |  | 3161.764072 | 3161.764072 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -10.887583999999947 | -10.887583999999947
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 0.5143219551459294 | - | - | - | - | - | - | - | - | - | - | - | 1.0358144210526314 | 1.0358144210526314
 | Revenue | 7397 | 1 |  | 6510 | 6510 |  |  |  |  |  |  |  |  |  |  |  | 304 | 304
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 6510 |  |  |  |  |  |  |  |  |  |  |  | 304 | 304
 | JSV | 84 | 0.0113559551169393 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | 0 | 0
```

#### Sheet: P&L 01.26

- Rows: 96
- Columns: 67
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Jan.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1523026030823307 |  |  | 0.4856780448540707 | -0.035814421052631405 | 0.5757953507014029 | - | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1126.5823550000002 | 0.10628818139992456 |  | 3161.764072 | -10.887583999999947 | 287.32188 | -68.249718 | 0 | -103.77090800000002 | 0 | -59.942714 | -148.97841799999998 | -27.227869000000002 | -91.39503599999999 | -130.069899 | -102.982116 | -33.281793 | -79.77793600000003
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 1.0358144210526314 | 0.42420464929859714 | - | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 7397 | 1 |  | 6510 | 304 | 499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 304 | 499 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 84 | 0.0113559551169393 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: Data exp

- Rows: 718
- Columns: 26
- Header row used: 3
- Columns:
  - `Ngày hạch toán` -> `ngày hạch toán`
  - `Ngày chứng từ` -> `ngày chứng từ`
  - `Số chứng từ` -> `số chứng từ`
  - `Diễn giải (SVC)` -> `diễn giải (svc)`
  - `Tài khoản` -> `tài khoản`
  - `TK đối ứng` -> `tk đối ứng`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `Dư Nợ` -> `dư nợ`
  - `Dư Có` -> `dư có`
  - `Mã đối tượng` -> `mã đối tượng`
  - `Tên đối tượng` -> `tên đối tượng`
  - `Mã khoản mục CP` -> `mã khoản mục cp`
  - `Tên khoản mục CP` -> `tên khoản mục cp`
  - `Mã công trình` -> `mã công trình`
  - `Tên công trình` -> `tên công trình`
  - `Mã thống kê` -> `mã thống kê`
  - `Tên thống kê` -> `tên thống kê`
  - `Mã đơn vị` -> `mã đơn vị`
  - `Tên đơn vị` -> `tên đơn vị`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `BU` -> `bu`
  - `Cost center` -> `cost center`
  - `Cost items` -> `cost items`
- Preview first 10 rows:

```text
SỔ CHI TIẾT CÁC TÀI KHOẢN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Loại tiền: VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Ngày hạch toán | Ngày chứng từ | Số chứng từ | Diễn giải (SVC) | Tài khoản | TK đối ứng | Phát sinh Nợ | Phát sinh Có | Dư Nợ | Dư Có | Mã đối tượng | Tên đối tượng | Mã khoản mục CP | Tên khoản mục CP | Mã công trình | Tên công trình | Mã thống kê | Tên thống kê | Mã đơn vị | Tên đơn vị
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: Data Rev

- Rows: 353
- Columns: 29
- Header row used: 3
- Columns:
  - `Items` -> `items`
  - `Unit` -> `unit`
  - `Y2026` -> `y2026`
  - `(%)` -> `(%)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
  - `Note` -> `note`
  - `Y2025` -> `y2025`
  - `% Growth vs 2025` -> `% growth vs 2025`
  - `Plan 2026` -> `plan 2026`
  - `% KH 2026` -> `% kh 2026`
  - `Plan N` -> `plan n`
  - `% Plan N` -> `% plan n`
  - `Plan Q2` -> `plan q2`
  - `% Plan Q2` -> `% plan q2`
  - `Plan YTD` -> `plan ytd`
  - `%` -> `%`
- Preview first 10 rows:

```text
SAVVYCOM REVENUE REPORT - YEAR 2026 |  |  |  | - | - | - | - | - | - | - | - | - | - | - | - |  |  | 0 | 
1000000 |  | TRUE |  |  | -0.11 | 0.35 | -0.21 | 0.13 | -0.1 | -0.22 | -0.21 | -0.04 | -0.09 | -0.15 | -0.13 |  |  |  | 
Items | Unit | Y2026 | (%) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Note | Y2025 | % Growth vs 2025 | Plan 2026
Rev Dev with JSV |  | 73757 |  | 7363 | 6533 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 |  |  | 0 | -
Total (incl JSV) |  | 75433 |  | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  | - | Total
Dev | Tr.VND | 73676 | 1 | 7312 | 6503 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 | . | 104304 | -0.2936 | 198005
DHN |  | 62510 | 0.8484 | 6510 | 5409 | 7258 | 7299 | 8085 | 7045 | 5372 | 3653 | 3490 | 3039 | 2702 | 2648 |  |  |  | 84819
DDN |  | 6618 | 0.0898 | 304 | 848 | 1029 | 874 | 1224 | 914 | 539 | 261 | 255 | 136 | 129 | 106 |  |  |  | 45819
DDX |  | 2618 | 0.0355 | 499 | 222 | 215 | 239 | 442 | 278 | 181 | 181 | 181 | 181 | - | - |  |  |  | 26868
BFSI |  | 1929 | 0.0262 | - | 24 | 180 | 156 | 183 | 201 | 210 | 192 | 183 | 201 | 192 | 210 |  |  |  | 40500
```

#### Sheet: Data Plan

- Rows: 42
- Columns: 24
- Header row used: 3
- Columns:
  - `Y.2026` -> `y.2026`
  - `Service` -> `service`
  - `Company` -> `company`
  - `Khối` -> `khối`
  - `Department` -> `department`
  - `EXP/REV bộ phận` -> `exp/rev bộ phận`
  - `PnL bộ phận (BOD review)` -> `pnl bộ phận (bod review)`
  - `EXP/REV Total` -> `exp/rev total`
  - `EXP (m.VND)` -> `exp (m.vnd)`
  - `REV (m.VND)` -> `rev (m.vnd)`
  - `PnL Y2025` -> `pnl y2025`
  - `Diff (vs 2024)` -> `diff (vs 2024)`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Y.2026 |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Y.2026 | Service | Company | Khối | Department |  |  | EXP/REV bộ phận | PnL bộ phận (BOD review) | EXP/REV Total | EXP (m.VND) | REV (m.VND) | PnL Y2025 | Diff (vs 2024) |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  | Y.2026 |  |  | Y.2025 |  |  |  |  |  |  | 
SVC | Software | SOL | Software | Software |  |  |  |  | 0.78821258295468 | 186656.75067950666 | 198919.0235 | 0.8065409674127325 |  |  |  |  |  |  | 
 |  |  | DEV | Total |  |  |  | 0.55 | 0.5638428587751437 |  |  | 0.607 | -0.043157141224856255 |  |  |  |  |  | 
 |  |  |  | DEV HN |  |  | 0.5395530046963543 | 0.5 | 0.23006391446685 | 45764.08920833333 | 84818.5235 | 0.5446238859586952 | -0.005070881262340898 |  |  |  |  |  | 
 |  |  |  | DEV DN |  |  | 0.5533084889291443 | 0.52 | 0.12744766465234533 | 25351.765 | 45818.5 | 0.6399877650897227 | -0.08667927616057836 |  |  |  |  |  | 
 |  |  |  | BFSI (new domain) |  |  | 0.541343621399177 | 0.55 | 0.11021779757865474 | 21924.416666666668 | 40500 |  |  |  |  |  |  |  | 
 |  |  |  | DX |  |  | 0.6272226621553524 |  | 0.08760097296576563 | 17425.5 | 27782 |  |  |  |  |  |  |  | 
```

#### Sheet: Data HC

- Rows: 6
- Columns: 30
- Header row used: 1
- Data HC Cost center source column: `T01`
- Columns:
  - `T01` -> `t01`
  - `Y2026` -> `y2026`
  - `HN` -> `hn`
  - `DN` -> `dn`
  - `DX` -> `dx`
  - `BFSI` -> `bfsi`
  - `Internal` -> `internal`
  - `DRM` -> `drm`
  - `PQA` -> `pqa`
  - `DEV` -> `dev`
  - `MKT` -> `mkt`
  - `REV` -> `rev`
  - `TPC` -> `tpc`
  - `SHK` -> `shk`
  - `ANU` -> `anu`
  - `VNX` -> `vnx`
  - `IML` -> `iml`
  - `JPN` -> `jpn`
  - `SBC` -> `sbc`
  - `SJP` -> `sjp`
  - `STH` -> `sth`
  - `SKOR` -> `skor`
  - `BOD` -> `bod`
  - `ACC` -> `acc`
  - `ADM` -> `adm`
  - `HRM` -> `hrm`
  - `TA` -> `ta`
  - `IOD` -> `iod`
  - `SAV` -> `sav`
  - `JSV` -> `jsv`
- Preview first 10 rows:

```text
T01 | Y2026 | HN | DN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML | JPN | SBC | SJP
Total MM | 138 | 49 | 17.5 | 4 | 4.5 | 0 | 5 | 0 | 1.5 | 7 | 2.5 | 5 | 7 | 3 | 2 | 3 | 1 | 1 | 0
Delivery | 81.5 | 49 | 17.5 | 4 | 4.5 | 0 | 5 | 0 | 1.5 |  |  |  |  |  |  |  |  |  | 
Sale | 31.5 |  |  |  |  |  |  |  |  | 7 | 2.5 | 5 | 7 | 3 | 2 | 3 | 1 | 1 | 0
Support | 25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Intern | 19 | 1 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 1 | 0 | 1 | 1 | 0 | 0 | 0
```

#### Sheet: Data Y25

- Rows: 96
- Columns: 22
- Header row used: 3
- Columns:
  - `SAVVYCOM` -> `savvycom`
  - `Y2025` -> `y2025`
  - `P&L Actutal` -> `p&l actutal`
  - `P&L 2024` -> `p&l 2024`
  - `Plan Y.2025` -> `plan y.2025`
  - `P&L Plan (worst)` -> `p&l plan (worst)`
  - `%/Exp` -> `%/exp`
  - `Pnl Plan Y.25 (Base)` -> `pnl plan y.25 (base)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND | 20918.164533264688 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2025 | P&L Actutal | P&L 2024 | Plan Y.2025 | P&L Plan (worst) | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1955667651584168 |  |  |  |  |  |  | -0.15551575878430762 | -0.09257420645641186 | 0.20633819207459209 | 0.13982875157887756 | 0.05700403409569055 | 0.2512059053302526 | 0.29331112784229263 | 0.1978044493548375 | 0.17651199192880573 | 0.2830233182303144 | 0.24915933417308403
 | Net Profit before tax | 20917.164533264662 | 0.1955667651584168 | 0.11132129363648201 | 24917.068576166726 | 0.8394713234153078 |  |  | -911.693880599998 | -422.29509659999985 | 1811.4765340000004 | 1053.8893006500002 | 503.9726654400001 | 2732.417034230003 | 3131.9762231000004 | 1596.5394103265999 | 1612.1463561229984 | 3124.905110713202 | 2031.6839586618535
 | Expense/Revenue | 0.826594336386893 |  |  | 0.830273062445563 |  |  |  | 1.1546626877965573 | 1.087239490369491 | 0.7923232244755245 | 0.8819266562757064 | 0.9497771961950006 | 0.7622135084353833 | 0.7139243761846787 | 0.812883128314614 | 0.8372020343121104 | 0.7338163179547023 | 0.769352777809221
 | Revenue | 106956.64223070281 | 1 | 1 | 146806.80000000002 | 1 |  |  | 6449 | 6739 | 8580 | 7537 | 8841 | 10877.200640000001 | 10678 | 8071.3018111266 | 9133.353142222999 | 11041.1577754532 | 8154.1555142
 | Offshore | 103674.8015007028 | 0.9693161578228946 | 0.9875531036645389 | 139423.80000000002 | 0.9497094140053458 |  |  | 6449 | 6722 | 8417 | 7469 | 8701.80832 | 10614.093760000002 | 10274 | 7486.5818111266 | 8535.473142223 | 10693.2141384532 | 7922.8355142
 | SKOR | 107.40792 | 0.0010042192589434866 |  | 3183 | 0.02168155698509878 |  |  | 0 | 0 | 0 | 0 | 37.19168 | -1.8937600000000003 | 18 | 18 | 18 | 18.11 | 0
```

### Financial report YTD 2026.02 v1.1.xlsx

- Size: 569870 bytes
- Type: financial_report_ytd
- Sheets: Tổng hợp, FR by items.26, P&L by BU.26, P&L by BU Detail.26, P&L 02.26, P&L 01.26, Data exp, Data Rev, Data Plan, Data HC, Data Y25
- Report year: 2026
- Report month: 2
- Version: v1.1
- Warnings:
  - Financial report YTD 2026.02 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2

#### Sheet: Tổng hợp

- Rows: 54
- Columns: 15
- Header row used: 1
- Columns:
  - `Y.2026 REV (m.VND)` -> `y.2026 rev (m.vnd)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  | Y.2026 REV (m.VND) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actual REV month | 7397 | 6654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Plan REV month | 7771.15 | 7656.3099999999995 | 11414.7935 | 13667.279999999999 | 16450.28 | 18910.28 | 19190.78 | 20548.28 | 22600.78 | 22413.28 | 22568.28 | 22816.53 |  |  |  |  | 
 |  | % REV/plan Month | 0.9518539727067423 | 0.8690870667462525 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Actutal REV YTD | 7397 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 | 14051 |  |  |  |  | 
 |  | Plan REV YTD | 7771.15 | 15427.46 | 26842.2535 | 40509.5335 | 56959.8135 | 75870.09349999999 | 95060.87349999999 | 115609.15349999999 | 138209.93349999998 | 160623.21349999998 | 183191.49349999998 | 206008.02349999998 |  |  |  |  | 
 |  | % REV/plan YTD | 0.9518539727067423 | 0.910778572752741 | 0.52346573658579 | 0.34685662326869304 | 0.2466826897177253 | 0.1851981373925683 | 0.14781055004717583 | 0.12153881915587247 | 0.10166418320431361 | 0.08747801574770511 | 0.07670115970750575 | 0.06820608130343041 |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 PnL (Software) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actutal PnL month (software) | 0.8507666165732258 | 1.06108542980163 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
```

#### Sheet: FR by items.26

- Rows: 77
- Columns: 18
- Header row used: 1
- Columns:
  - `Unit: Tr.VND` -> `unit: tr.vnd`
- Preview first 10 rows:

```text
Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
SAVVYCOM | YTD2026 | %/Rev | %/Exp | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  | 
Margin | 0.09465300940938046 |  |  | 0.21579479488581985 | -0.041577942026756916 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Net Profit before tax | 1307.7259780000004 | 0.09306995786776745 |  | 1578.1073350000006 | -270.3813570000002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Revenue | 14051 | 1 |  | 7397 | 6654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
DHN | 11919 | 0.8482670272578464 |  | 6510 | 5409 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
DDN | 1152 | 0.08198704718525372 |  | 304 | 848 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
DDX | 721 |  |  | 499 | 222 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
BFSI | 24 |  |  | - | 24 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
JSV | 235 | 0.016724788271297416 |  | 84 | 151 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU.26

- Rows: 92
- Columns: 19
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2026 | P&L | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.09306995786776745 |  |  |  | 0.21334423888062723 | -0.04063440892696112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Net Profit before tax | 1307.7259780000004 | 0.09306995786776745 |  |  | 1578.1073349999997 | -270.3813569999993 |  |  |  |  |  |  |  |  |  |  |  | 
 | Expense/Revenue | 0.9370292412639669 |  |  |  | 0.8476973969176694 | 1.0363360721370602 | - | - | - | - | - | - | - | - | - | - |  | 
 | Revenue | 14051 | 1 |  |  | 7397 | 6654 |  |  |  |  |  |  |  |  |  |  |  | 
 | Customer | 13816 | 0.9832752117287026 |  |  | 7313 | 6503 |  |  |  |  |  |  |  |  |  |  |  | 
 | JSV | 235 | 0.016724788271297416 |  |  | 84 | 151 |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU Detail.26

- Rows: 92
- Columns: 412
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  | Total | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec | Jan
 | SAVVYCOM | Y2026 | %/Rev | %/Exp | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DDN | DDN
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery
 | Margin | 0.09306995786776738 |  |  | 0.3860283811561373 | 0.4856780448540707 | 0.26609506433721586 | - | - | - | - | - | - | - | - | - | - | 0.4008435859375001 | -0.035814421052631405
 | Net profit before tax | 1307.7259779999995 | 0.09306995786776738 |  | 4601.072275 | 3161.764072 | 1439.3082030000005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 461.77181100000007 | -10.887583999999947
 | Expense/Revenue | 0.9370292412639665 |  |  | 0.6139716188438628 | 0.5143219551459294 | 0.7339049356627841 | - | - | - | - | - | - | - | - | - | - | 0.5991564140625 | 1.0358144210526314
 | Revenue | 14051 | 1 |  | 11919 | 6510 | 5409 |  |  |  |  |  |  |  |  |  |  | 1152 | 304
 | Customer | 13816 | 0.9832752117287026 |  | 11919 | 6510 | 5409 |  |  |  |  |  |  |  |  |  |  | 1152 | 304
 | JSV | 235 | 0.016724788271297416 |  | 0 |  | 0 |  |  |  |  |  |  |  |  |  |  | 0 | 0
```

#### Sheet: P&L 02.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Feb.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | -0.03633607213706028 |  |  | 0.26609506433721586 | 0.5573813620283019 | -0.06486582432432436 | -3.2855032083333335 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | -241.7802239999991 | 0.10628818139992456 |  | 1439.3082030000005 | 472.659395 | -14.400213000000008 | -78.85207700000001 | 0 | -92.15218199999995 | 0 | -77.173302 | -156.23588200000006 | -165.07078199999998 | -129.42782900000003 | -133.666188 | -96.53318800000001 | -23.366087999999998 | -90.98430199999997
 | Expense/Revenue | 1.0363360721370602 |  |  | 0.7339049356627841 | 0.4426186379716981 | 1.0648658243243243 | 4.285503208333334 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 6654 | 1 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 6503 | 0.977306883077848 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 151 | 0.02269311692215209 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 01.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Jan.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1523026030823307 |  |  | 0.4856780448540707 | -0.035814421052631405 | 0.5757953507014029 | - | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1126.5823550000002 | 0.10628818139992456 |  | 3161.764072 | -10.887583999999947 | 287.32188 | -68.249718 | 0 | -103.77090800000002 | 0 | -59.942714 | -148.97841799999998 | -27.227869000000002 | -91.39503599999999 | -130.069899 | -102.982116 | -33.281793 | -79.77793600000003
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 1.0358144210526314 | 0.42420464929859714 | - | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 7397 | 1 |  | 6510 | 304 | 499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 304 | 499 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 84 | 0.0113559551169393 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: Data exp

- Rows: 1422
- Columns: 27
- Header row used: 3
- Columns:
  - `Ngày hạch toán` -> `ngày hạch toán`
  - `Ngày chứng từ` -> `ngày chứng từ`
  - `Số chứng từ` -> `số chứng từ`
  - `Diễn giải (SVC)` -> `diễn giải (svc)`
  - `Tài khoản` -> `tài khoản`
  - `TK đối ứng` -> `tk đối ứng`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `Dư Nợ` -> `dư nợ`
  - `Dư Có` -> `dư có`
  - `Mã đối tượng` -> `mã đối tượng`
  - `Tên đối tượng` -> `tên đối tượng`
  - `Mã khoản mục CP` -> `mã khoản mục cp`
  - `Tên khoản mục CP` -> `tên khoản mục cp`
  - `Mã công trình` -> `mã công trình`
  - `Tên công trình` -> `tên công trình`
  - `Mã thống kê` -> `mã thống kê`
  - `Tên thống kê` -> `tên thống kê`
  - `Mã đơn vị` -> `mã đơn vị`
  - `Tên đơn vị` -> `tên đơn vị`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `BU` -> `bu`
  - `Cost center` -> `cost center`
  - `Cost items` -> `cost items`
- Preview first 10 rows:

```text
SỔ CHI TIẾT CÁC TÀI KHOẢN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Loại tiền: VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Ngày hạch toán | Ngày chứng từ | Số chứng từ | Diễn giải (SVC) | Tài khoản | TK đối ứng | Phát sinh Nợ | Phát sinh Có | Dư Nợ | Dư Có | Mã đối tượng | Tên đối tượng | Mã khoản mục CP | Tên khoản mục CP | Mã công trình | Tên công trình | Mã thống kê | Tên thống kê | Mã đơn vị | Tên đơn vị
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: Data Rev

- Rows: 352
- Columns: 29
- Header row used: 3
- Columns:
  - `Items` -> `items`
  - `Unit` -> `unit`
  - `Y2026` -> `y2026`
  - `(%)` -> `(%)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
  - `Note` -> `note`
  - `Y2025` -> `y2025`
  - `% Growth vs 2025` -> `% growth vs 2025`
  - `Plan 2026` -> `plan 2026`
  - `% KH 2026` -> `% kh 2026`
  - `Plan N` -> `plan n`
  - `% Plan N` -> `% plan n`
  - `Plan Q2` -> `plan q2`
  - `% Plan Q2` -> `% plan q2`
  - `Plan YTD` -> `plan ytd`
  - `%` -> `%`
- Preview first 10 rows:

```text
SAVVYCOM REVENUE REPORT - YEAR 2026 |  |  |  | - | - | - | - | - | - | - | - | - | - | - | - |  |  | 0 | 
1000000 |  | TRUE |  |  | -0.11 | 0.35 | -0.21 | 0.13 | -0.1 | -0.22 | -0.21 | -0.04 | -0.09 | -0.15 | -0.13 |  |  |  | 
Items | Unit | Y2026 | (%) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Note | Y2025 | % Growth vs 2025 | Plan 2026
Rev Dev with JSV |  | 73757 |  | 7363 | 6533 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 |  |  | 0 | -
Total (incl JSV) |  | 75433 |  | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  | - | Total
Dev | Tr.VND | 73676 | 1 | 7312 | 6503 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 | . | 104304 | -0.2936 | 198005
DHN |  | 62510 | 0.8484 | 6510 | 5409 | 7258 | 7299 | 8085 | 7045 | 5372 | 3653 | 3490 | 3039 | 2702 | 2648 |  |  |  | 84819
DDN |  | 6618 | 0.0898 | 304 | 848 | 1029 | 874 | 1224 | 914 | 539 | 261 | 255 | 136 | 129 | 106 |  |  |  | 45819
DDX |  | 2618 | 0.0355 | 499 | 222 | 215 | 239 | 442 | 278 | 181 | 181 | 181 | 181 | - | - |  |  |  | 26868
BFSI |  | 1929 | 0.0262 | - | 24 | 180 | 156 | 183 | 201 | 210 | 192 | 183 | 201 | 192 | 210 |  |  |  | 40500
```

#### Sheet: Data Plan

- Rows: 42
- Columns: 24
- Header row used: 3
- Columns:
  - `Y.2026` -> `y.2026`
  - `Service` -> `service`
  - `Company` -> `company`
  - `Khối` -> `khối`
  - `Department` -> `department`
  - `EXP/REV bộ phận` -> `exp/rev bộ phận`
  - `PnL bộ phận (BOD review)` -> `pnl bộ phận (bod review)`
  - `EXP/REV Total` -> `exp/rev total`
  - `EXP (m.VND)` -> `exp (m.vnd)`
  - `REV (m.VND)` -> `rev (m.vnd)`
  - `PnL Y2025` -> `pnl y2025`
  - `Diff (vs 2024)` -> `diff (vs 2024)`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Y.2026 |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Y.2026 | Service | Company | Khối | Department |  |  | EXP/REV bộ phận | PnL bộ phận (BOD review) | EXP/REV Total | EXP (m.VND) | REV (m.VND) | PnL Y2025 | Diff (vs 2024) |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  | Y.2026 |  |  | Y.2025 |  |  |  |  |  |  | 
SVC | Software | SOL | Software | Software |  |  |  |  | 0.78821258295468 | 186656.75067950666 | 198919.0235 | 0.8065409674127325 |  |  |  |  |  |  | 
 |  |  | DEV | Total |  |  |  | 0.55 | 0.5638428587751437 |  |  | 0.607 | -0.043157141224856255 |  |  |  |  |  | 
 |  |  |  | DEV HN |  |  | 0.5395530046963543 | 0.5 | 0.23006391446685 | 45764.08920833333 | 84818.5235 | 0.5446238859586952 | -0.005070881262340898 |  |  |  |  |  | 
 |  |  |  | DEV DN |  |  | 0.5533084889291443 | 0.52 | 0.12744766465234533 | 25351.765 | 45818.5 | 0.6399877650897227 | -0.08667927616057836 |  |  |  |  |  | 
 |  |  |  | BFSI (new domain) |  |  | 0.541343621399177 | 0.55 | 0.11021779757865474 | 21924.416666666668 | 40500 |  |  |  |  |  |  |  | 
 |  |  |  | DX |  |  | 0.6272226621553524 |  | 0.08760097296576563 | 17425.5 | 27782 |  |  |  |  |  |  |  | 
```

#### Sheet: Data HC

- Rows: 7
- Columns: 30
- Header row used: 1
- Data HC Cost center source column: `T02`
- Columns:
  - `T02` -> `t02`
  - `Y2026` -> `y2026`
  - `HN` -> `hn`
  - `DN` -> `dn`
  - `DX` -> `dx`
  - `BFSI` -> `bfsi`
  - `Internal` -> `internal`
  - `DRM` -> `drm`
  - `PQA` -> `pqa`
  - `DEV` -> `dev`
  - `MKT` -> `mkt`
  - `REV` -> `rev`
  - `TPC` -> `tpc`
  - `SHK` -> `shk`
  - `ANU` -> `anu`
  - `VNX` -> `vnx`
  - `IML` -> `iml`
  - `JPN` -> `jpn`
  - `SBC` -> `sbc`
  - `SJP` -> `sjp`
  - `STH` -> `sth`
  - `SKOR` -> `skor`
  - `BOD` -> `bod`
  - `ACC` -> `acc`
  - `ADM` -> `adm`
  - `HRM` -> `hrm`
  - `TA` -> `ta`
  - `IOD` -> `iod`
  - `SAV` -> `sav`
  - `JSV` -> `jsv`
- Preview first 10 rows:

```text
T02 | Y2026 | HN | DN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML | JPN | SBC | SJP
Total MM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
Delivery | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
Sale | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
Support | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
Intern | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: Data Y25

- Rows: 96
- Columns: 22
- Header row used: 3
- Columns:
  - `SAVVYCOM` -> `savvycom`
  - `Y2025` -> `y2025`
  - `P&L Actutal` -> `p&l actutal`
  - `P&L 2024` -> `p&l 2024`
  - `Plan Y.2025` -> `plan y.2025`
  - `P&L Plan (worst)` -> `p&l plan (worst)`
  - `%/Exp` -> `%/exp`
  - `Pnl Plan Y.25 (Base)` -> `pnl plan y.25 (base)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND | 20918.164533264688 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2025 | P&L Actutal | P&L 2024 | Plan Y.2025 | P&L Plan (worst) | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1955667651584168 |  |  |  |  |  |  | -0.15551575878430762 | -0.09257420645641186 | 0.20633819207459209 | 0.13982875157887756 | 0.05700403409569055 | 0.2512059053302526 | 0.29331112784229263 | 0.1978044493548375 | 0.17651199192880573 | 0.2830233182303144 | 0.24915933417308403
 | Net Profit before tax | 20917.164533264662 | 0.1955667651584168 | 0.11132129363648201 | 24917.068576166726 | 0.8394713234153078 |  |  | -911.693880599998 | -422.29509659999985 | 1811.4765340000004 | 1053.8893006500002 | 503.9726654400001 | 2732.417034230003 | 3131.9762231000004 | 1596.5394103265999 | 1612.1463561229984 | 3124.905110713202 | 2031.6839586618535
 | Expense/Revenue | 0.826594336386893 |  |  | 0.830273062445563 |  |  |  | 1.1546626877965573 | 1.087239490369491 | 0.7923232244755245 | 0.8819266562757064 | 0.9497771961950006 | 0.7622135084353833 | 0.7139243761846787 | 0.812883128314614 | 0.8372020343121104 | 0.7338163179547023 | 0.769352777809221
 | Revenue | 106956.64223070281 | 1 | 1 | 146806.80000000002 | 1 |  |  | 6449 | 6739 | 8580 | 7537 | 8841 | 10877.200640000001 | 10678 | 8071.3018111266 | 9133.353142222999 | 11041.1577754532 | 8154.1555142
 | Offshore | 103674.8015007028 | 0.9693161578228946 | 0.9875531036645389 | 139423.80000000002 | 0.9497094140053458 |  |  | 6449 | 6722 | 8417 | 7469 | 8701.80832 | 10614.093760000002 | 10274 | 7486.5818111266 | 8535.473142223 | 10693.2141384532 | 7922.8355142
 | SKOR | 107.40792 | 0.0010042192589434866 |  | 3183 | 0.02168155698509878 |  |  | 0 | 0 | 0 | 0 | 37.19168 | -1.8937600000000003 | 18 | 18 | 18 | 18.11 | 0
```

### Financial report YTD 2026.03 v1.1.xlsx

- Size: 689638 bytes
- Type: financial_report_ytd
- Sheets: Tổng hợp, FR by items.26, P&L by BU.26, P&L by BU Detail.26, P&L 03.26, P&L 02.26, P&L 01.26, Data exp, Data Rev, Data Plan, Data HC, Data Y25
- Report year: 2026
- Report month: 3
- Version: v1.1
- Warnings:
  - Financial report YTD 2026.03 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2

#### Sheet: Tổng hợp

- Rows: 54
- Columns: 15
- Header row used: 1
- Columns:
  - `Y.2026 REV (m.VND)` -> `y.2026 rev (m.vnd)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  | Y.2026 REV (m.VND) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actual REV month | 7397 | 6654 | 8960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Plan REV month | 7771.15 | 7656.3099999999995 | 11414.7935 | 13667.279999999999 | 16450.28 | 18910.28 | 19190.78 | 20548.28 | 22600.78 | 22413.28 | 22568.28 | 22816.53 |  |  |  |  | 
 |  | % REV/plan Month | 0.9518539727067423 | 0.8690870667462525 | 0.7849463067378311 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
 |  | Actutal REV YTD | 7397 | 14051 | 23011 | 23011 | 23011 | 23011 | 23011 | 23011 | 23011 | 23011 | 23011 | 23011 |  |  |  |  | 
 |  | Plan REV YTD | 7771.15 | 15427.46 | 26842.2535 | 40509.5335 | 56959.8135 | 75870.09349999999 | 95060.87349999999 | 115609.15349999999 | 138209.93349999998 | 160623.21349999998 | 183191.49349999998 | 206008.02349999998 |  |  |  |  | 
 |  | % REV/plan YTD | 0.9518539727067423 | 0.910778572752741 | 0.8572678147160782 | 0.5680391259010672 | 0.4039865755529554 | 0.3032947362849896 | 0.24206594314536783 | 0.1990413328301033 | 0.1664930979798207 | 0.14326073734043432 | 0.1256117277083065 | 0.11169953290678507 |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 PnL | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actutal PnL month (software) | 0.8507666165732258 | 1.06108542980163 | 0.8252621510020737 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 
```

#### Sheet: FR by items.26

- Rows: 77
- Columns: 18
- Header row used: 1
- Columns:
  - `Unit: Tr.VND` -> `unit: tr.vnd`
- Preview first 10 rows:

```text
Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
SAVVYCOM | YTD2026 | %/Rev | %/Exp | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  | 
Margin | 0.13882432918481652 |  |  | 0.21579479488581985 | -0.041577942026756916 | 0.20911584657912943 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Net Profit before tax | 3123.269758000002 | 0.13572942323236722 |  | 1578.1073350000006 | -270.3813570000002 | 1815.5437800000018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Revenue | 23011 | 1 |  | 7397 | 6654 | 8960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
DHN | 19177 | 0.8333840337230021 |  | 6510 | 5409 | 7258 |  |  |  |  |  |  |  |  |  |  |  |  | 
DDN | 2181 | 0.09478075702924688 |  | 304 | 848 | 1029 |  |  |  |  |  |  |  |  |  |  |  |  | 
DDX | 936 |  |  | 499 | 222 | 215 |  |  |  |  |  |  |  |  |  |  |  |  | 
BFSI | 204 |  |  | - | 24 | 180 |  |  |  |  |  |  |  |  |  |  |  |  | 
JSV | 513 | 0.022293685628612402 |  | 84 | 151 | 278 |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU.26

- Rows: 92
- Columns: 19
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2026 | P&L | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.05683047142670898 |  |  |  | 0.21334423888062723 | -0.04063440892696112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Net Profit before tax | 1307.7259780000004 | 0.05683047142670898 |  |  | 1578.1073349999997 | -270.3813569999993 |  |  |  |  |  |  |  |  |  |  |  | 
 | Expense/Revenue | 0.8872438201295035 |  |  |  | 0.8476973969176694 | 1.0363360721370602 | 0.8091707227678576 | - | - | - | - | - | - | - | - | - |  | 
 | Revenue | 23011 | 1 |  |  | 7397 | 6654 | 8960 |  |  |  |  |  |  |  |  |  |  | 
 | Customer | 22498 | 0.9777063143713876 |  |  | 7313 | 6503 | 8682 |  |  |  |  |  |  |  |  |  |  | 
 | JSV | 513 | 0.022293685628612402 |  |  | 84 | 151 | 278 |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU Detail.26

- Rows: 92
- Columns: 412
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  | Total | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec | Jan
 | SAVVYCOM | Y2026 | %/Rev | %/Exp | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DDN | DDN
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery
 | Margin | 0.1357294232323672 |  |  | 0.4152468847056369 | 0.4856780448540707 | 0.26609506433721586 | 0.46322915858363173 | - | - | - | - | - | - | - | - | - | 0.5095421022466758 | -0.035814421052631405
 | Net profit before tax | 3123.2697580000013 | 0.1357294232323672 |  | 7963.1895079999995 | 3161.764072 | 1439.3082030000005 | 3362.117232999999 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1111.3113250000001 | -10.887583999999947
 | Expense/Revenue | 0.8872438201295032 |  |  | 0.584753115294363 | 0.5143219551459294 | 0.7339049356627841 | 0.5367708414163683 | - | - | - | - | - | - | - | - | - | 0.4904578977533241 | 1.0358144210526314
 | Revenue | 23011 | 1 |  | 19177 | 6510 | 5409 | 7258 |  |  |  |  |  |  |  |  |  | 2181 | 304
 | Customer | 22498 | 0.9777063143713876 |  | 19177 | 6510 | 5409 | 7258 |  |  |  |  |  |  |  |  |  | 2181 | 304
 | JSV | 513 | 0.022293685628612402 |  | 0 |  | 0 | 0 |  |  |  |  |  |  |  |  |  | 0 | 0
```

#### Sheet: P&L 03.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Mar.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.19082927723214282 |  |  | 0.46322915858363173 | 0.6312337356656949 | -0.18424859069767446 | -0.12546410000000002 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1709.8303239999998 | 0.10628818139992456 |  | 3362.117232999999 | 649.539514 | -39.61344700000001 | -22.583538000000004 | 0 | -96.25580499999998 | 0 | -140.80287199999998 | -142.53172399999994 | -171.8397400000001 | -151.31211299999995 | -150.56280699999996 | -150.85862099999997 | -23.764395000000007 | -92.99173999999996
 | Expense/Revenue | 0.8091707227678576 |  |  | 0.5367708414163683 | 0.3687662643343051 | 1.1842485906976745 | 1.1254641 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 8960 | 1 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 8682 | 0.9689732142857143 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 278 | 0.031026785714285715 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 02.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Feb.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | -0.03633607213706028 |  |  | 0.26609506433721586 | 0.5573813620283019 | -0.06486582432432436 | -3.2855032083333335 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | -241.7802239999991 | 0.10628818139992456 |  | 1439.3082030000005 | 472.659395 | -14.400213000000008 | -78.85207700000001 | 0 | -92.15218199999995 | 0 | -77.173302 | -156.23588200000006 | -165.07078199999998 | -129.42782900000003 | -133.666188 | -96.53318800000001 | -23.366087999999998 | -90.98430199999997
 | Expense/Revenue | 1.0363360721370602 |  |  | 0.7339049356627841 | 0.4426186379716981 | 1.0648658243243243 | 4.285503208333334 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 6654 | 1 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 6503 | 0.977306883077848 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 151 | 0.02269311692215209 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 01.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Jan.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1523026030823307 |  |  | 0.4856780448540707 | -0.035814421052631405 | 0.5757953507014029 | - | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1126.5823550000002 | 0.10628818139992456 |  | 3161.764072 | -10.887583999999947 | 287.32188 | -68.249718 | 0 | -103.77090800000002 | 0 | -59.942714 | -148.97841799999998 | -27.227869000000002 | -91.39503599999999 | -130.069899 | -102.982116 | -33.281793 | -79.77793600000003
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 1.0358144210526314 | 0.42420464929859714 | - | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 7397 | 1 |  | 6510 | 304 | 499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 304 | 499 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 84 | 0.0113559551169393 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: Data exp

- Rows: 2186
- Columns: 27
- Header row used: 3
- Columns:
  - `Ngày hạch toán` -> `ngày hạch toán`
  - `Ngày chứng từ` -> `ngày chứng từ`
  - `Số chứng từ` -> `số chứng từ`
  - `Diễn giải (SVC)` -> `diễn giải (svc)`
  - `Tài khoản` -> `tài khoản`
  - `TK đối ứng` -> `tk đối ứng`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `Dư Nợ` -> `dư nợ`
  - `Dư Có` -> `dư có`
  - `Mã đối tượng` -> `mã đối tượng`
  - `Tên đối tượng` -> `tên đối tượng`
  - `Mã khoản mục CP` -> `mã khoản mục cp`
  - `Tên khoản mục CP` -> `tên khoản mục cp`
  - `Mã công trình` -> `mã công trình`
  - `Tên công trình` -> `tên công trình`
  - `Mã thống kê` -> `mã thống kê`
  - `Tên thống kê` -> `tên thống kê`
  - `Mã đơn vị` -> `mã đơn vị`
  - `Tên đơn vị` -> `tên đơn vị`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `BU` -> `bu`
  - `Cost center` -> `cost center`
  - `Cost items` -> `cost items`
  - `Note` -> `note`
- Preview first 10 rows:

```text
SỔ CHI TIẾT CÁC TÀI KHOẢN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Loại tiền: VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Ngày hạch toán | Ngày chứng từ | Số chứng từ | Diễn giải (SVC) | Tài khoản | TK đối ứng | Phát sinh Nợ | Phát sinh Có | Dư Nợ | Dư Có | Mã đối tượng | Tên đối tượng | Mã khoản mục CP | Tên khoản mục CP | Mã công trình | Tên công trình | Mã thống kê | Tên thống kê | Mã đơn vị | Tên đơn vị
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: Data Rev

- Rows: 352
- Columns: 29
- Header row used: 3
- Columns:
  - `Items` -> `items`
  - `Unit` -> `unit`
  - `Y2026` -> `y2026`
  - `(%)` -> `(%)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
  - `Note` -> `note`
  - `Y2025` -> `y2025`
  - `% Growth vs 2025` -> `% growth vs 2025`
  - `Plan 2026` -> `plan 2026`
  - `% KH 2026` -> `% kh 2026`
  - `Plan N` -> `plan n`
  - `% Plan N` -> `% plan n`
  - `Plan Q2` -> `plan q2`
  - `% Plan Q2` -> `% plan q2`
  - `Plan YTD` -> `plan ytd`
  - `%` -> `%`
- Preview first 10 rows:

```text
SAVVYCOM REVENUE REPORT - YEAR 2026 |  |  |  | - | - | - | - | - | - | - | - | - | - | - | - |  |  | 0 | 
1000000 |  | TRUE |  |  | -0.11 | 0.35 | -0.21 | 0.13 | -0.1 | -0.22 | -0.21 | -0.04 | -0.09 | -0.15 | -0.13 |  |  |  | 
Items | Unit | Y2026 | (%) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Note | Y2025 | % Growth vs 2025 | Plan 2026
Rev Dev with JSV |  | 73757 |  | 7363 | 6533 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 |  |  | 0 | -
Total (incl JSV) |  | 75433 |  | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  | - | Total
Dev | Tr.VND | 73676 | 1 | 7312 | 6503 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 | . | 104304 | -0.2936 | 198005
DHN |  | 62510 | 0.8484 | 6510 | 5409 | 7258 | 7299 | 8085 | 7045 | 5372 | 3653 | 3490 | 3039 | 2702 | 2648 |  |  |  | 84819
DDN |  | 6618 | 0.0898 | 304 | 848 | 1029 | 874 | 1224 | 914 | 539 | 261 | 255 | 136 | 129 | 106 |  |  |  | 45819
DDX |  | 2618 | 0.0355 | 499 | 222 | 215 | 239 | 442 | 278 | 181 | 181 | 181 | 181 | - | - |  |  |  | 26868
BFSI |  | 1929 | 0.0262 | - | 24 | 180 | 156 | 183 | 201 | 210 | 192 | 183 | 201 | 192 | 210 |  |  |  | 40500
```

#### Sheet: Data Plan

- Rows: 42
- Columns: 24
- Header row used: 3
- Columns:
  - `Y.2026` -> `y.2026`
  - `Service` -> `service`
  - `Company` -> `company`
  - `Khối` -> `khối`
  - `Department` -> `department`
  - `EXP/REV bộ phận` -> `exp/rev bộ phận`
  - `PnL bộ phận (BOD review)` -> `pnl bộ phận (bod review)`
  - `EXP/REV Total` -> `exp/rev total`
  - `EXP (m.VND)` -> `exp (m.vnd)`
  - `REV (m.VND)` -> `rev (m.vnd)`
  - `PnL Y2025` -> `pnl y2025`
  - `Diff (vs 2024)` -> `diff (vs 2024)`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Y.2026 |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Y.2026 | Service | Company | Khối | Department |  |  | EXP/REV bộ phận | PnL bộ phận (BOD review) | EXP/REV Total | EXP (m.VND) | REV (m.VND) | PnL Y2025 | Diff (vs 2024) |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  | Y.2026 |  |  | Y.2025 |  |  |  |  |  |  | 
SVC | Software | SOL | Software | Software |  |  |  |  | 0.78821258295468 | 186656.75067950666 | 198919.0235 | 0.8065409674127325 |  |  |  |  |  |  | 
 |  |  | DEV | Total |  |  |  | 0.55 | 0.5638428587751437 |  |  | 0.607 | -0.043157141224856255 |  |  |  |  |  | 
 |  |  |  | DEV HN |  |  | 0.5395530046963543 | 0.5 | 0.23006391446685 | 45764.08920833333 | 84818.5235 | 0.5446238859586952 | -0.005070881262340898 |  |  |  |  |  | 
 |  |  |  | DEV DN |  |  | 0.5533084889291443 | 0.52 | 0.12744766465234533 | 25351.765 | 45818.5 | 0.6399877650897227 | -0.08667927616057836 |  |  |  |  |  | 
 |  |  |  | BFSI (new domain) |  |  | 0.541343621399177 | 0.55 | 0.11021779757865474 | 21924.416666666668 | 40500 |  |  |  |  |  |  |  | 
 |  |  |  | DX |  |  | 0.6272226621553524 |  | 0.08760097296576563 | 17425.5 | 27782 |  |  |  |  |  |  |  | 
```

#### Sheet: Data HC

- Rows: 6
- Columns: 30
- Header row used: 1
- Data HC Cost center source column: `T03`
- Columns:
  - `T03` -> `t03`
  - `Y2026` -> `y2026`
  - `HN` -> `hn`
  - `DN` -> `dn`
  - `DX` -> `dx`
  - `BFSI` -> `bfsi`
  - `Internal` -> `internal`
  - `DRM` -> `drm`
  - `PQA` -> `pqa`
  - `DEV` -> `dev`
  - `MKT` -> `mkt`
  - `REV` -> `rev`
  - `TPC` -> `tpc`
  - `SHK` -> `shk`
  - `ANU` -> `anu`
  - `VNX` -> `vnx`
  - `IML` -> `iml`
  - `JPN` -> `jpn`
  - `SBC` -> `sbc`
  - `SJP` -> `sjp`
  - `STH` -> `sth`
  - `SKOR` -> `skor`
  - `BOD` -> `bod`
  - `ACC` -> `acc`
  - `ADM` -> `adm`
  - `HRM` -> `hrm`
  - `TA` -> `ta`
  - `IOD` -> `iod`
  - `SAV` -> `sav`
  - `JSV` -> `jsv`
- Preview first 10 rows:

```text
T03 | Y2026 | HN | DN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML | JPN | SBC | SJP
Total MM | 153 | 50 | 17.5 | 5 | 5 | 0 | 5 | 0 | 1.5 | 7 | 2.5 | 8 | 7 | 3 | 2 | 3 | 1 | 1.5 | 0
Delivery | 84 | 50 | 17.5 | 5 | 5 | 0 | 5 | 0 | 1.5 |  |  |  |  |  |  |  |  |  | 
Sale | 45 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 7 | 2.5 | 8 | 7 | 3 | 2 | 3 | 1 | 1.5 | 0
Support | 24 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  | 0 | 0
Intern | 19 | 0 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 1 | 0 | 1 | 1 | 0 | 0 | 0
```

#### Sheet: Data Y25

- Rows: 96
- Columns: 22
- Header row used: 3
- Columns:
  - `SAVVYCOM` -> `savvycom`
  - `Y2025` -> `y2025`
  - `P&L Actutal` -> `p&l actutal`
  - `P&L 2024` -> `p&l 2024`
  - `Plan Y.2025` -> `plan y.2025`
  - `P&L Plan (worst)` -> `p&l plan (worst)`
  - `%/Exp` -> `%/exp`
  - `Pnl Plan Y.25 (Base)` -> `pnl plan y.25 (base)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND | 20918.164533264688 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2025 | P&L Actutal | P&L 2024 | Plan Y.2025 | P&L Plan (worst) | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1955667651584168 |  |  |  |  |  |  | -0.15551575878430762 | -0.09257420645641186 | 0.20633819207459209 | 0.13982875157887756 | 0.05700403409569055 | 0.2512059053302526 | 0.29331112784229263 | 0.1978044493548375 | 0.17651199192880573 | 0.2830233182303144 | 0.24915933417308403
 | Net Profit before tax | 20917.164533264662 | 0.1955667651584168 | 0.11132129363648201 | 24917.068576166726 | 0.8394713234153078 |  |  | -911.693880599998 | -422.29509659999985 | 1811.4765340000004 | 1053.8893006500002 | 503.9726654400001 | 2732.417034230003 | 3131.9762231000004 | 1596.5394103265999 | 1612.1463561229984 | 3124.905110713202 | 2031.6839586618535
 | Expense/Revenue | 0.826594336386893 |  |  | 0.830273062445563 |  |  |  | 1.1546626877965573 | 1.087239490369491 | 0.7923232244755245 | 0.8819266562757064 | 0.9497771961950006 | 0.7622135084353833 | 0.7139243761846787 | 0.812883128314614 | 0.8372020343121104 | 0.7338163179547023 | 0.769352777809221
 | Revenue | 106956.64223070281 | 1 | 1 | 146806.80000000002 | 1 |  |  | 6449 | 6739 | 8580 | 7537 | 8841 | 10877.200640000001 | 10678 | 8071.3018111266 | 9133.353142222999 | 11041.1577754532 | 8154.1555142
 | Offshore | 103674.8015007028 | 0.9693161578228946 | 0.9875531036645389 | 139423.80000000002 | 0.9497094140053458 |  |  | 6449 | 6722 | 8417 | 7469 | 8701.80832 | 10614.093760000002 | 10274 | 7486.5818111266 | 8535.473142223 | 10693.2141384532 | 7922.8355142
 | SKOR | 107.40792 | 0.0010042192589434866 |  | 3183 | 0.02168155698509878 |  |  | 0 | 0 | 0 | 0 | 37.19168 | -1.8937600000000003 | 18 | 18 | 18 | 18.11 | 0
```

### Financial report YTD 2026.04 v1.1.xlsx

- Size: 39513318 bytes
- Type: financial_report_ytd
- Sheets: Tổng hợp, FR by items.26, P&L by BU.26, P&L by BU Detail.26, P&L 04.26, P&L 03.26, P&L 02.26, P&L 01.26, Data exp, Data Rev, Data Plan, Data HC, Data Y25
- Report year: 2026
- Report month: 4
- Version: v1.1
- Warnings:
  - Financial report YTD 2026.04 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2

#### Sheet: Tổng hợp

- Rows: 55
- Columns: 15
- Header row used: 1
- Columns:
  - `Forecast` -> `forecast`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Forecast |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 REV (m.VND) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actual REV month | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  |  |  | 
 |  | Plan REV month | 7771.15 | 7656.3099999999995 | 11414.7935 | 13667.279999999999 | 16450.28 | 18910.28 | 19190.78 | 20548.28 | 22600.78 | 22413.28 | 22568.28 | 22816.53 |  |  |  |  | 
 |  | % REV/plan Month | 0.9517252916235049 | 0.869217677967585 | 0.7849463067378311 | 0.6645067635989019 | 0.6109926396389606 | 0.4541973995096847 | 0.3362552225600002 | 0.21159921901005826 | 0.1845069063988057 | 0.1614667732701327 | 0.1366962834562492 | 0.1325793185905131 |  |  |  |  | 
 |  | Actutal REV YTD | 7396 | 14051 | 23011 | 32093 | 42144 | 50733 | 57186 | 61534 | 65704 | 69323 | 72408 | 75433 |  |  |  |  | 
 |  | Plan REV YTD | 7771.15 | 15427.46 | 26842.2535 | 40509.5335 | 56959.8135 | 75870.09349999999 | 95060.87349999999 | 115609.15349999999 | 138209.93349999998 | 160623.21349999998 | 183191.49349999998 | 206008.02349999998 |  |  |  |  | 
 |  | % REV/plan YTD | 0.9517252916235049 | 0.910778572752741 | 0.8572678147160782 | 0.7922332652880341 | 0.7398900630178503 | 0.668682449956385 | 0.6015724229590632 | 0.5322588924587187 | 0.47539274736717824 | 0.4315876795728533 | 0.3952585276564712 | 0.36616534986560856 |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 PnL | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
```

#### Sheet: FR by items.26

- Rows: 77
- Columns: 18
- Header row used: 1
- Columns:
  - `Unit: Tr.VND` -> `unit: tr.vnd`
- Preview first 10 rows:

```text
Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
SAVVYCOM | YTD2026 | %/Rev | %/Exp | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  | 
Margin | 0.16274653363806102 |  |  | 0.21579479488581985 | -0.041577942026756916 | 0.20911584657912943 | 0.22556186461251182 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Net Profit before tax | 5055.883814000003 | 0.15753852285545145 |  | 1578.1073350000006 | -270.3813570000002 | 1815.5437800000018 | 1932.6140560000013 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Revenue | 32093 | 1 |  | 7397 | 6654 | 8960 | 9082 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
DHN | 26476 | 0.8249774094039198 |  | 6510 | 5409 | 7258 | 7299 |  |  |  |  |  |  |  |  |  |  |  | 
DDN | 3055 | 0.09519209796528838 |  | 304 | 848 | 1029 | 874 |  |  |  |  |  |  |  |  |  |  |  | 
DDX | 1175 |  |  | 499 | 222 | 215 | 239 |  |  |  |  |  |  |  |  |  |  |  | 
BFSI | 360 |  |  | - | 24 | 180 | 156 |  |  |  |  |  |  |  |  |  |  |  | 
JSV | 1027 | 0.03200074782662886 |  | 84 | 151 | 278 | 514 |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU.26

- Rows: 92
- Columns: 19
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2026 | P&L | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1575385228554513 |  |  |  | 0.21334423888062723 | -0.04063440892696112 | 0.20262765401785673 | 0.21279608632459834 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Net Profit before tax | 5055.883813999999 | 0.1575385228554513 |  |  | 1578.1073349999997 | -270.3813569999993 | 1815.5437799999963 | 1932.6140560000022 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Expense/Revenue | 0.8640475699373696 |  |  |  | 0.8476973969176694 | 1.0363360721370602 | 0.8091707227678576 | 0.8052753927548996 | - | - | - | - | - | - | - | - |  | 
 | Revenue | 32093 | 1 |  |  | 7397 | 6654 | 8960 | 9082 |  |  |  |  |  |  |  |  |  | 
 | Customer | 31066 | 0.9679992521733711 |  |  | 7313 | 6503 | 8682 | 8568 |  |  |  |  |  |  |  |  |  | 
 | JSV | 1027 | 0.03200074782662886 |  |  | 84 | 151 | 278 | 514 |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU Detail.26

- Rows: 93
- Columns: 412
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  | Total | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec | Jan
 | SAVVYCOM | Y2026 | %/Rev | %/Exp | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DDN | DDN
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery
 | Margin | 0.15753852285545136 |  |  | 0.4393208741501738 | 0.4856780448540707 | 0.26609506433721586 | 0.46322915858363173 | 0.5025715791204277 | - | - | - | - | - | - | - | - | 0.4464448369885433 | -0.035814421052631405
 | Net profit before tax | 5055.883814000001 | 0.15753852285545136 |  | 11631.459464000001 | 3161.764072 | 1439.3082030000005 | 3362.117232999999 | 3668.269956000002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1363.8889769999998 | -10.887583999999947
 | Expense/Revenue | 0.8640475699373696 |  |  | 0.5606791258498262 | 0.5143219551459294 | 0.7339049356627841 | 0.5367708414163683 | 0.4974284208795723 | - | - | - | - | - | - | - | - | 0.5535551630114567 | 1.0358144210526314
 | Revenue | 32093 | 1 |  | 26476 | 6510 | 5409 | 7258 | 7299 |  |  |  |  |  |  |  |  | 3055 | 304
 | Customer | 31066 | 0.9679992521733711 |  | 26476 | 6510 | 5409 | 7258 | 7299 |  |  |  |  |  |  |  |  | 3055 | 304
 | JSV | 1027 | 0.03200074782662886 |  | 0 |  | 0 | 0 | 0 |  |  |  |  |  |  |  |  | 0 | 0
```

#### Sheet: P&L 04.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
  - `P&L theo khối` -> `p&l theo khối`
  - `0.5887024319561156` -> `0.5887024319561156`
  - `0.1508344438608776` -> `0.1508344438608776`
  - `0.061938971041620744` -> `0.061938971041620744`
  - `0.610763423034829` -> `0.610763423034829`
  - `0.13906876611086075` -> `0.13906876611086075`
  - `0.08343139454086562` -> `0.08343139454086562`
- Preview first 10 rows:

```text
 | P&L theo khối |  |  |  | 0.5887024319561156 |  |  |  |  |  |  |  | 0.1508344438608776 |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Apr.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.19472460724510054 |  |  | 0.5025715791204277 | 0.2889904485125855 | -0.46507016317991606 | -0.4656950192307691 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1768.4888830000032 | 0.19472460724510054 |  | 3668.269956000002 | 252.57765199999972 | -111.15176899999994 | -72.64842299999998 | 0 | -116.09054100000003 | 0 | -96.95931200000001 | -171.753533 | -163.37910399999987 | -208.24053699999985 | -173.75784400000015 | -123.1145049999999 | -36.36069500000001 | -145.172593
 | Expense/Revenue | 0.8052753927548996 |  |  | 0.4974284208795723 | 0.7110095514874145 | 1.4650701631799161 | 1.4656950192307692 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 9082 | 1 |  | 7299 | 874 | 239 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 8568 | 0.9434045364457168 |  | 7299 | 874 | 239 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 514 | 0.056595463554283194 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 03.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Mar.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.19082927723214282 |  |  | 0.46322915858363173 | 0.6312337356656949 | -0.18424859069767446 | -0.12546410000000002 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1709.8303239999998 | 0.10628818139992456 |  | 3362.117232999999 | 649.539514 | -39.61344700000001 | -22.583538000000004 | 0 | -96.25580499999998 | 0 | -140.80287199999998 | -142.53172399999994 | -171.8397400000001 | -151.31211299999995 | -150.56280699999996 | -150.85862099999997 | -23.764395000000007 | -92.99173999999996
 | Expense/Revenue | 0.8091707227678576 |  |  | 0.5367708414163683 | 0.3687662643343051 | 1.1842485906976745 | 1.1254641 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 8960 | 1 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 8682 | 0.9689732142857143 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 278 | 0.031026785714285715 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 02.26

- Rows: 94
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Feb.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | -0.03633607213706028 |  |  | 0.26609506433721586 | 0.5573813620283019 | -0.06486582432432436 | -3.2855032083333335 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | -241.7802239999991 | 0.10628818139992456 |  | 1439.3082030000005 | 472.659395 | -14.400213000000008 | -78.85207700000001 | 0 | -92.15218199999995 | 0 | -77.173302 | -156.23588200000006 | -165.07078199999998 | -129.42782900000003 | -133.666188 | -96.53318800000001 | -23.366087999999998 | -90.98430199999997
 | Expense/Revenue | 1.0363360721370602 |  |  | 0.7339049356627841 | 0.4426186379716981 | 1.0648658243243243 | 4.285503208333334 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 6654 | 1 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 6503 | 0.977306883077848 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 151 | 0.02269311692215209 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 01.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Jan.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1523026030823307 |  |  | 0.4856780448540707 | -0.035814421052631405 | 0.5757953507014029 | - | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1126.5823550000002 | 0.10628818139992456 |  | 3161.764072 | -10.887583999999947 | 287.32188 | -68.249718 | 0 | -103.77090800000002 | 0 | -59.942714 | -148.97841799999998 | -27.227869000000002 | -91.39503599999999 | -130.069899 | -102.982116 | -33.281793 | -79.77793600000003
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 1.0358144210526314 | 0.42420464929859714 | - | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 7397 | 1 |  | 6510 | 304 | 499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 304 | 499 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 84 | 0.0113559551169393 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: Data exp

- Rows: 1047959
- Columns: 31
- Header row used: 3
- Columns:
  - `Ngày hạch toán` -> `ngày hạch toán`
  - `Ngày chứng từ` -> `ngày chứng từ`
  - `Số chứng từ` -> `số chứng từ`
  - `Diễn giải (SVC)` -> `diễn giải (svc)`
  - `Tài khoản` -> `tài khoản`
  - `TK đối ứng` -> `tk đối ứng`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `Dư Nợ` -> `dư nợ`
  - `Dư Có` -> `dư có`
  - `Mã đối tượng` -> `mã đối tượng`
  - `Tên đối tượng` -> `tên đối tượng`
  - `Mã khoản mục CP` -> `mã khoản mục cp`
  - `Tên khoản mục CP` -> `tên khoản mục cp`
  - `Mã công trình` -> `mã công trình`
  - `Tên công trình` -> `tên công trình`
  - `Mã thống kê` -> `mã thống kê`
  - `Tên thống kê` -> `tên thống kê`
  - `Mã đơn vị` -> `mã đơn vị`
  - `Tên đơn vị` -> `tên đơn vị`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `BU` -> `bu`
  - `Cost center` -> `cost center`
  - `Cost items` -> `cost items`
  - `Note` -> `note`
  - `DDN` -> `ddn`
  - `Delivery` -> `delivery`
- Preview first 10 rows:

```text
SỔ CHI TIẾT CÁC TÀI KHOẢN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Loại tiền: Tổng hợp; Từ ngày 01/01/2026 đến ngày 21/4/2026 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Ngày hạch toán | Ngày chứng từ | Số chứng từ | Diễn giải (SVC) | Tài khoản | TK đối ứng | Phát sinh Nợ | Phát sinh Có | Dư Nợ | Dư Có | Mã đối tượng | Tên đối tượng | Mã khoản mục CP | Tên khoản mục CP | Mã công trình | Tên công trình | Mã thống kê | Tên thống kê | Mã đơn vị | Tên đơn vị
 |  |  |  |  |  |  |  | 299592770 | 0 | CÔNG NGHỆ ĐẠI PHÁT | CÔNG TY CỔ PHẦN ỨNG DỤNG PHÁT TRIỂN CÔNG NGHỆ ĐẠI PHÁT | CPK | Miscellaneous expenses | JSV2023 | Headhunt (Job Savvy) |  |  | JSV | Job Savvy
 |  |  |  |  |  |  |  | 299717570 | 0 | FLY AIRWAYS | CÔNG TY CỔ PHẦN HÀNG KHÔNG FLY AIRWAYS | CPK | Miscellaneous expenses |  |  |  |  | JSV | Job Savvy
 |  |  |  |  |  |  |  | 300917570 | 0 | HNEW | Hiệp hội nữ doanh nhân Hà Nội | CPK | Miscellaneous expenses |  |  |  |  | JSV | Job Savvy
 |  |  |  |  |  |  |  | 300986570 | 0 |  |  | CP khác PTDA | PE-Other | TB_J&J_001 | Phát triển phần mềm dự án J&J |  |  | DHN | Phòng phát triển phần mềm (Dev VP Hà Nội)
 |  |  |  |  |  |  |  | 301055570 | 0 |  |  | CP khác PTDA | PE-Other | TB_MAY_001 | Phát triển phần mềm dự án MAY |  |  | DHN | Phòng phát triển phần mềm (Dev VP Hà Nội)
 |  |  |  |  |  |  |  | 301400570 | 0 |  |  | CP khác PTDA | PE-Other | RAZ001 | Phát triển phần mềm dự án RAZ |  |  | DHN | Phòng phát triển phần mềm (Dev VP Hà Nội)
 |  |  |  |  |  |  |  | 301469570 | 0 |  |  | CP khác PTDA | PE-Other | TB_SMU_001 | Singapore Management University |  |  | DHN | Phòng phát triển phần mềm (Dev VP Hà Nội)
```

#### Sheet: Data Rev

- Rows: 352
- Columns: 29
- Header row used: 3
- Columns:
  - `Items` -> `items`
  - `Unit` -> `unit`
  - `Y2026` -> `y2026`
  - `(%)` -> `(%)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
  - `Note` -> `note`
  - `Y2025` -> `y2025`
  - `% Growth vs 2025` -> `% growth vs 2025`
  - `Plan 2026` -> `plan 2026`
  - `% KH 2026` -> `% kh 2026`
  - `Plan N` -> `plan n`
  - `% Plan N` -> `% plan n`
  - `Plan Q2` -> `plan q2`
  - `% Plan Q2` -> `% plan q2`
  - `Plan YTD` -> `plan ytd`
  - `%` -> `%`
- Preview first 10 rows:

```text
SAVVYCOM REVENUE REPORT - YEAR 2026 |  |  |  | - | - | - | - | - | - | - | - | - | - | - | - |  |  | 0 | 
1000000 |  | TRUE |  |  | -0.11 | 0.35 | -0.21 | 0.13 | -0.1 | -0.22 | -0.21 | -0.04 | -0.09 | -0.15 | -0.13 |  |  |  | 
Items | Unit | Y2026 | (%) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Note | Y2025 | % Growth vs 2025 | Plan 2026
Rev Dev with JSV |  | 73757 |  | 7363 | 6533 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 |  |  | 0 | -
Total (incl JSV) |  | 75433 |  | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  | - | Total
Dev | Tr.VND | 73676 | 1 | 7312 | 6503 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 | . | 104304 | -0.2936 | 198005
DHN |  | 62510 | 0.8484 | 6510 | 5409 | 7258 | 7299 | 8085 | 7045 | 5372 | 3653 | 3490 | 3039 | 2702 | 2648 |  |  |  | 84819
DDN |  | 6618 | 0.0898 | 304 | 848 | 1029 | 874 | 1224 | 914 | 539 | 261 | 255 | 136 | 129 | 106 |  |  |  | 45819
DDX |  | 2618 | 0.0355 | 499 | 222 | 215 | 239 | 442 | 278 | 181 | 181 | 181 | 181 | - | - |  |  |  | 26868
BFSI |  | 1929 | 0.0262 | - | 24 | 180 | 156 | 183 | 201 | 210 | 192 | 183 | 201 | 192 | 210 |  |  |  | 40500
```

#### Sheet: Data Plan

- Rows: 42
- Columns: 24
- Header row used: 3
- Columns:
  - `Y.2026` -> `y.2026`
  - `Service` -> `service`
  - `Company` -> `company`
  - `Khối` -> `khối`
  - `Department` -> `department`
  - `EXP/REV bộ phận` -> `exp/rev bộ phận`
  - `PnL bộ phận (BOD review)` -> `pnl bộ phận (bod review)`
  - `EXP/REV Total` -> `exp/rev total`
  - `EXP (m.VND)` -> `exp (m.vnd)`
  - `REV (m.VND)` -> `rev (m.vnd)`
  - `PnL Y2025` -> `pnl y2025`
  - `Diff (vs 2024)` -> `diff (vs 2024)`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Y.2026 |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Y.2026 | Service | Company | Khối | Department |  |  | EXP/REV bộ phận | PnL bộ phận (BOD review) | EXP/REV Total | EXP (m.VND) | REV (m.VND) | PnL Y2025 | Diff (vs 2024) |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  | Y.2026 |  |  | Y.2025 |  |  |  |  |  |  | 
SVC | Software | SOL | Software | Software |  |  |  |  | 0.78821258295468 | 186656.75067950666 | 198919.0235 | 0.8065409674127325 |  |  |  |  |  |  | 
 |  |  | DEV | Total |  |  |  | 0.55 | 0.5638428587751437 |  |  | 0.607 | -0.043157141224856255 |  |  |  |  |  | 
 |  |  |  | DEV HN |  |  | 0.5395530046963543 | 0.5 | 0.23006391446685 | 45764.08920833333 | 84818.5235 | 0.5446238859586952 | -0.005070881262340898 |  |  |  |  |  | 
 |  |  |  | DEV DN |  |  | 0.5533084889291443 | 0.52 | 0.12744766465234533 | 25351.765 | 45818.5 | 0.6399877650897227 | -0.08667927616057836 |  |  |  |  |  | 
 |  |  |  | BFSI (new domain) |  |  | 0.541343621399177 | 0.55 | 0.11021779757865474 | 21924.416666666668 | 40500 |  |  |  |  |  |  |  | 
 |  |  |  | DX |  |  | 0.6272226621553524 |  | 0.08760097296576563 | 17425.5 | 27782 |  |  |  |  |  |  |  | 
```

#### Sheet: Data HC

- Rows: 6
- Columns: 30
- Header row used: 1
- Data HC Cost center source column: `T04`
- Columns:
  - `T04` -> `t04`
  - `Y2026` -> `y2026`
  - `HN` -> `hn`
  - `DN` -> `dn`
  - `DX` -> `dx`
  - `BFSI` -> `bfsi`
  - `Internal` -> `internal`
  - `DRM` -> `drm`
  - `PQA` -> `pqa`
  - `DEV` -> `dev`
  - `MKT` -> `mkt`
  - `REV` -> `rev`
  - `TPC` -> `tpc`
  - `SHK` -> `shk`
  - `ANU` -> `anu`
  - `VNX` -> `vnx`
  - `IML` -> `iml`
  - `JPN` -> `jpn`
  - `SBC` -> `sbc`
  - `SJP` -> `sjp`
  - `STH` -> `sth`
  - `SKOR` -> `skor`
  - `BOD` -> `bod`
  - `ACC` -> `acc`
  - `ADM` -> `adm`
  - `HRM` -> `hrm`
  - `TA` -> `ta`
  - `IOD` -> `iod`
  - `SAV` -> `sav`
  - `JSV` -> `jsv`
- Preview first 10 rows:

```text
T04 | Y2026 | HN | DN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML | JPN | SBC | SJP
Total MM | 154 | 45.25 | 20.5 | 10 | 6 | 0 | 4.25 | 0 | 1.5 | 6 | 1.75 | 7 | 8 | 3 | 2 | 3 | 1 | 2.75 | 0
Delivery | 87.5 | 45.25 | 20.5 | 10 | 6 | 0 | 4.25 | 0 | 1.5 |  |  |  |  |  |  |  |  |  | 
Sale | 43.5 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 6 | 1.75 | 7 | 8 | 3 | 2 | 3 | 1 | 2.75 | 0
Support | 23 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  | 0 | 0
Intern | 25 | 0 | 7 | 2 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0
```

#### Sheet: Data Y25

- Rows: 96
- Columns: 22
- Header row used: 3
- Columns:
  - `SAVVYCOM` -> `savvycom`
  - `Y2025` -> `y2025`
  - `P&L Actutal` -> `p&l actutal`
  - `P&L 2024` -> `p&l 2024`
  - `Plan Y.2025` -> `plan y.2025`
  - `P&L Plan (worst)` -> `p&l plan (worst)`
  - `%/Exp` -> `%/exp`
  - `Pnl Plan Y.25 (Base)` -> `pnl plan y.25 (base)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND | 20918.164533264688 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2025 | P&L Actutal | P&L 2024 | Plan Y.2025 | P&L Plan (worst) | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1955667651584168 |  |  |  |  |  |  | -0.15551575878430762 | -0.09257420645641186 | 0.20633819207459209 | 0.13982875157887756 | 0.05700403409569055 | 0.2512059053302526 | 0.29331112784229263 | 0.1978044493548375 | 0.17651199192880573 | 0.2830233182303144 | 0.24915933417308403
 | Net Profit before tax | 20917.164533264662 | 0.1955667651584168 | 0.11132129363648201 | 24917.068576166726 | 0.8394713234153078 |  |  | -911.693880599998 | -422.29509659999985 | 1811.4765340000004 | 1053.8893006500002 | 503.9726654400001 | 2732.417034230003 | 3131.9762231000004 | 1596.5394103265999 | 1612.1463561229984 | 3124.905110713202 | 2031.6839586618535
 | Expense/Revenue | 0.826594336386893 |  |  | 0.830273062445563 |  |  |  | 1.1546626877965573 | 1.087239490369491 | 0.7923232244755245 | 0.8819266562757064 | 0.9497771961950006 | 0.7622135084353833 | 0.7139243761846787 | 0.812883128314614 | 0.8372020343121104 | 0.7338163179547023 | 0.769352777809221
 | Revenue | 106956.64223070281 | 1 | 1 | 146806.80000000002 | 1 |  |  | 6449 | 6739 | 8580 | 7537 | 8841 | 10877.200640000001 | 10678 | 8071.3018111266 | 9133.353142222999 | 11041.1577754532 | 8154.1555142
 | Offshore | 103674.8015007028 | 0.9693161578228946 | 0.9875531036645389 | 139423.80000000002 | 0.9497094140053458 |  |  | 6449 | 6722 | 8417 | 7469 | 8701.80832 | 10614.093760000002 | 10274 | 7486.5818111266 | 8535.473142223 | 10693.2141384532 | 7922.8355142
 | SKOR | 107.40792 | 0.0010042192589434866 |  | 3183 | 0.02168155698509878 |  |  | 0 | 0 | 0 | 0 | 37.19168 | -1.8937600000000003 | 18 | 18 | 18 | 18.11 | 0
```

### Financial report YTD 2026.05 v0.2.xlsx

- Size: 21672748 bytes
- Type: financial_report_ytd
- Sheets: Tổng hợp, FR by items.26, P&L by BU.26, P&L by BU Detail.26, P&L 05.26, P&L 04.26, P&L 03.26, P&L 02.26, P&L 01.26, Data exp, Data Rev, Data HC, Data Plan, Data Y25
- Report year: 2026
- Report month: 5
- Version: v0.2
- Warnings:
  - Financial report YTD 2026.05 v0.2.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2

#### Sheet: Tổng hợp

- Rows: 61
- Columns: 15
- Header row used: 1
- Columns:
  - `Forecast` -> `forecast`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  | Forecast |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 REV (m.VND) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
 |  | Actual REV month | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  |  |  | 
 |  | Plan REV month | 7771.15 | 7656.3099999999995 | 11414.7935 | 13667.279999999999 | 16450.28 | 18910.28 | 19190.78 | 20548.28 | 22600.78 | 22413.28 | 22568.28 | 22816.53 |  |  |  |  | 
 |  | % REV/plan Month | 0.9517252916235049 | 0.869217677967585 | 0.7849463067378311 | 0.6645067635989019 | 0.6109926396389606 | 0.4541973995096847 | 0.3362552225600002 | 0.21159921901005826 | 0.1845069063988057 | 0.1614667732701327 | 0.1366962834562492 | 0.1325793185905131 |  |  |  |  | 
 |  | Actutal REV YTD | 7396 | 14051 | 23011 | 32093 | 42144 | 50733 | 57186 | 61534 | 65704 | 69323 | 72408 | 75433 |  |  |  |  | 
 |  | Plan REV YTD | 7771.15 | 15427.46 | 26842.2535 | 40509.5335 | 56959.8135 | 75870.09349999999 | 95060.87349999999 | 115609.15349999999 | 138209.93349999998 | 160623.21349999998 | 183191.49349999998 | 206008.02349999998 |  |  |  |  | 
 |  | % REV/plan YTD | 0.9517252916235049 | 0.910778572752741 | 0.8572678147160782 | 0.7922332652880341 | 0.7398900630178503 | 0.668682449956385 | 0.6015724229590632 | 0.5322588924587187 | 0.47539274736717824 | 0.4315876795728533 | 0.3952585276564712 | 0.36616534986560856 |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  | Y.2026 PnL (Software) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  |  | 
```

#### Sheet: FR by items.26

- Rows: 83
- Columns: 18
- Header row used: 1
- Columns:
  - `Unit: Tr.VND` -> `unit: tr.vnd`
- Preview first 10 rows:

```text
Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
SAVVYCOM | YTD2026 | %/Rev | %/Exp | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  |  |  | 
Margin | 0.1936876181219513 |  |  | 0.21579479488581985 | -0.041577942026756916 | 0.20911584657912943 | 0.22556186461251182 | 0.29044780843567536 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Net Profit before tax | 7941.192343000002 | 0.18842996258067585 |  | 1578.1073350000006 | -270.3813570000002 | 1815.5437800000018 | 1932.6140560000013 | 2885.308528999999 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
Revenue | 42144 | 1 |  | 7397 | 6654 | 8960 | 9082 | 10051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  | 
DHN | 34561 | 0.8200692862566439 |  | 6510 | 5409 | 7258 | 7299 | 8085 |  |  |  |  |  |  |  |  |  |  | 
DDN | 4279 | 0.10153283978739559 |  | 304 | 848 | 1029 | 874 | 1224 |  |  |  |  |  |  |  |  |  |  | 
DDX | 1617 |  |  | 499 | 222 | 215 | 239 | 442 |  |  |  |  |  |  |  |  |  |  | 
BFSI | 543 |  |  | - | 24 | 180 | 156 | 183 |  |  |  |  |  |  |  |  |  |  | 
JSV | 1144 | 0.027145026575550492 |  | 84 | 151 | 278 | 514 | 117 |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU.26

- Rows: 92
- Columns: 19
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2026 | P&L | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.18842996258067574 |  |  |  | 0.21334423888062723 | -0.04063440892696112 | 0.20262765401785673 | 0.21279608632459834 | 0.2870668121579941 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Net Profit before tax | 7941.192342999998 | 0.18842996258067574 |  |  | 1578.1073349999997 | -270.3813569999993 | 1815.5437799999963 | 1932.6140560000022 | 2885.308528999999 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 
 | Expense/Revenue | 0.8285128311977982 |  |  |  | 0.8476973969176694 | 1.0363360721370602 | 0.8091707227678576 | 0.8052753927548996 | 0.7150498553377774 | - | - | - | - | - | - | - |  | 
 | Revenue | 42144 | 1 |  |  | 7397 | 6654 | 8960 | 9082 | 10051 |  |  |  |  |  |  |  |  | 
 | Customer | 41000 | 0.9728549734244495 |  |  | 7313 | 6503 | 8682 | 8568 | 9934 |  |  |  |  |  |  |  |  | 
 | JSV | 1144 | 0.027145026575550492 |  |  | 84 | 151 | 278 | 514 | 117 |  |  |  |  |  |  |  |  | 
```

#### Sheet: P&L by BU Detail.26

- Rows: 92
- Columns: 412
- Header row used: 1
- Columns:
  - `Plan` -> `plan`
  - `0.5` -> `0.5`
  - `0.52` -> `0.52`
  - `0.6272226621553524` -> `0.6272226621553524`
  - `0.55` -> `0.55`
  - `0.006` -> `0.006`
  - `0.014539649514748867` -> `0.014539649514748867`
  - `0.0905213726835283` -> `0.0905213726835283`
  - `0.08351067050861644` -> `0.08351067050861644`
  - `0.0918911381114354` -> `0.0918911381114354`
  - `0.06001991761892107` -> `0.06001991761892107`
  - `0.15193396226415096` -> `0.15193396226415096`
  - `0.18542592991913745` -> `0.18542592991913745`
  - `0.05` -> `0.05`
  - `0.05` -> `0.05`
  - `0.015` -> `0.015`
  - `0.03` -> `0.03`
  - `0.02` -> `0.02`
- Preview first 10 rows:

```text
 | Plan |  |  |  | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  | 0.52 | 
 | Unit: Tr.VND |  |  |  | Total | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec | Jan
 | SAVVYCOM | Y2026 | %/Rev | %/Exp | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DHN | DDN | DDN
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery
 | Margin | 0.18842996258067574 |  |  | 0.45440403807760193 | 0.4856780448540707 | 0.26609506433721586 | 0.46322915858363173 | 0.5025715791204277 | 0.5037969692022263 | - | - | - | - | - | - | - | 0.4711166980602946 | -0.035814421052631405
 | Net profit before tax | 7941.192342999999 | 0.18842996258067574 |  | 15704.65796 | 3161.764072 | 1439.3082030000005 | 3362.117232999999 | 3668.269956000002 | 4073.198495999999 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2015.9083510000005 | -10.887583999999947
 | Expense/Revenue | 0.8285128311977981 |  |  | 0.5455959619223981 | 0.5143219551459294 | 0.7339049356627841 | 0.5367708414163683 | 0.4974284208795723 | 0.4962030307977738 | - | - | - | - | - | - | - | 0.5288833019397055 | 1.0358144210526314
 | Revenue | 42144 | 1 |  | 34561 | 6510 | 5409 | 7258 | 7299 | 8085 |  |  |  |  |  |  |  | 4279 | 304
 | Customer | 41000 | 0.9728549734244495 |  | 34561 | 6510 | 5409 | 7258 | 7299 | 8085 |  |  |  |  |  |  |  | 4279 | 304
 | JSV | 1144 | 0.027145026575550492 |  | 0 |  | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  | 0 | 0
```

#### Sheet: P&L 05.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
  - `P&L theo khối` -> `p&l theo khối`
  - `0.5340344354741293` -> `0.5340344354741293`
  - `0.11327459261123418` -> `0.11327459261123418`
  - `0.06119897632076409` -> `0.06119897632076409`
  - `0.5921725507804877` -> `0.5921725507804877`
  - `0.13281902660975609` -> `0.13281902660975609`
  - `0.07812914426727408` -> `0.07812914426727408`
- Preview first 10 rows:

```text
 | P&L theo khối |  |  |  | 0.5340344354741293 |  |  |  |  |  |  |  | 0.11327459261123418 |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | May.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.28495014466222257 |  |  | 0.5037969692022263 | 0.5326955669934645 | 0.23238400678732993 | -0.16159566120218635 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 2864.033903999999 | 0.28495014466222257 |  | 4073.198495999999 | 652.0193740000007 | 102.71373099999983 | -29.5720060000001 | 0 | -90.23089800000002 | 0 | -79.22677899999996 | -161.167777 | -181.6776440000002 | -146.789306 | -144.53931899999998 | -74.71399500000007 | -34.99140600000001 | -108.05748200000005
 | Expense/Revenue | 0.7150498553377774 |  |  | 0.4962030307977738 | 0.4673044330065354 | 0.76761599321267 | 1.1615956612021863 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 10051 | 1 |  | 8085 | 1224 | 442 | 183 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 9934 | 0.9883593672271416 |  | 8085 | 1224 | 442 | 183 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 117 | 0.011640632772858423 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 04.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
  - `P&L theo khối` -> `p&l theo khối`
  - `0.5887024319561156` -> `0.5887024319561156`
  - `0.1508344438608776` -> `0.1508344438608776`
  - `0.061938971041620744` -> `0.061938971041620744`
  - `0.610763423034829` -> `0.610763423034829`
  - `0.13906876611086075` -> `0.13906876611086075`
  - `0.08343139454086562` -> `0.08343139454086562`
- Preview first 10 rows:

```text
 | P&L theo khối |  |  |  | 0.5887024319561156 |  |  |  |  |  |  |  | 0.1508344438608776 |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Apr.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.19472460724510054 |  |  | 0.5025715791204277 | 0.2889904485125855 | -0.46507016317991606 | -0.4656950192307691 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1768.4888830000032 | 0.19472460724510054 |  | 3668.269956000002 | 252.57765199999972 | -111.15176899999994 | -72.64842299999998 | 0 | -116.09054100000003 | 0 | -96.95931200000001 | -171.753533 | -163.37910399999987 | -208.24053699999985 | -173.75784400000015 | -123.1145049999999 | -36.36069500000001 | -145.172593
 | Expense/Revenue | 0.8052753927548996 |  |  | 0.4974284208795723 | 0.7110095514874145 | 1.4650701631799161 | 1.4656950192307692 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 9082 | 1 |  | 7299 | 874 | 239 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 8568 | 0.9434045364457168 |  | 7299 | 874 | 239 | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 514 | 0.056595463554283194 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 03.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Mar.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.19082927723214282 |  |  | 0.46322915858363173 | 0.6312337356656949 | -0.18424859069767446 | -0.12546410000000002 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1709.8303239999998 | 0.10628818139992456 |  | 3362.117232999999 | 649.539514 | -39.61344700000001 | -22.583538000000004 | 0 | -96.25580499999998 | 0 | -140.80287199999998 | -142.53172399999994 | -171.8397400000001 | -151.31211299999995 | -150.56280699999996 | -150.85862099999997 | -23.764395000000007 | -92.99173999999996
 | Expense/Revenue | 0.8091707227678576 |  |  | 0.5367708414163683 | 0.3687662643343051 | 1.1842485906976745 | 1.1254641 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 8960 | 1 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 8682 | 0.9689732142857143 |  | 7258 | 1029 | 215 | 180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 278 | 0.031026785714285715 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 02.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Feb.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | -0.03633607213706028 |  |  | 0.26609506433721586 | 0.5573813620283019 | -0.06486582432432436 | -3.2855032083333335 | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | -241.7802239999991 | 0.10628818139992456 |  | 1439.3082030000005 | 472.659395 | -14.400213000000008 | -78.85207700000001 | 0 | -92.15218199999995 | 0 | -77.173302 | -156.23588200000006 | -165.07078199999998 | -129.42782900000003 | -133.666188 | -96.53318800000001 | -23.366087999999998 | -90.98430199999997
 | Expense/Revenue | 1.0363360721370602 |  |  | 0.7339049356627841 | 0.4426186379716981 | 1.0648658243243243 | 4.285503208333334 | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 6654 | 1 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 6503 | 0.977306883077848 |  | 5409 | 848 | 222 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 151 | 0.02269311692215209 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: P&L 01.26

- Rows: 96
- Columns: 66
- Header row used: 1
- Columns:
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Delivery | Rev | Rev | Rev | Rev | Rev | Rev | Rev
 | SAVVYCOM | Jan.26 | %/Rev | %/Exp | DHN | DDN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1523026030823307 |  |  | 0.4856780448540707 | -0.035814421052631405 | 0.5757953507014029 | - | - | - | - | - | - | - | - | - | - | - | -
 | Net Profit before tax (loại trừ CP tài chính) | 1126.5823550000002 | 0.10628818139992456 |  | 3161.764072 | -10.887583999999947 | 287.32188 | -68.249718 | 0 | -103.77090800000002 | 0 | -59.942714 | -148.97841799999998 | -27.227869000000002 | -91.39503599999999 | -130.069899 | -102.982116 | -33.281793 | -79.77793600000003
 | Expense/Revenue | 0.8476973969176694 |  |  | 0.5143219551459294 | 1.0358144210526314 | 0.42420464929859714 | - | - | - | - | - | - | - | - | - | - | - | -
 | Revenue | 7397 | 1 |  | 6510 | 304 | 499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | Customer | 7313 | 0.9886440448830607 |  | 6510 | 304 | 499 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
 | JSV | 84 | 0.0113559551169393 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
```

#### Sheet: Data exp

- Rows: 1048555
- Columns: 31
- Header row used: 3
- Columns:
  - `Ngày hạch toán` -> `ngày hạch toán`
  - `Ngày chứng từ` -> `ngày chứng từ`
  - `Số chứng từ` -> `số chứng từ`
  - `Diễn giải (SVC)` -> `diễn giải (svc)`
  - `Tài khoản` -> `tài khoản`
  - `TK đối ứng` -> `tk đối ứng`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `Dư Nợ` -> `dư nợ`
  - `Dư Có` -> `dư có`
  - `Mã đối tượng` -> `mã đối tượng`
  - `Tên đối tượng` -> `tên đối tượng`
  - `Mã khoản mục CP` -> `mã khoản mục cp`
  - `Tên khoản mục CP` -> `tên khoản mục cp`
  - `Mã công trình` -> `mã công trình`
  - `Tên công trình` -> `tên công trình`
  - `Mã thống kê` -> `mã thống kê`
  - `Tên thống kê` -> `tên thống kê`
  - `Mã đơn vị` -> `mã đơn vị`
  - `Tên đơn vị` -> `tên đơn vị`
  - `Phát sinh Nợ` -> `phát sinh nợ`
  - `Phát sinh Có` -> `phát sinh có`
  - `BU` -> `bu`
  - `Cost center` -> `cost center`
  - `Cost items` -> `cost items`
  - `Note` -> `note`
  - `Note` -> `note`
  - `DDN` -> `ddn`
  - `Delivery` -> `delivery`
- Preview first 10 rows:

```text
SỔ CHI TIẾT CÁC TÀI KHOẢN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Loại tiền: Tổng hợp; Từ ngày 01/01/2026 đến ngày 31/5/2026 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Ngày hạch toán | Ngày chứng từ | Số chứng từ | Diễn giải (SVC) | Tài khoản | TK đối ứng | Phát sinh Nợ | Phát sinh Có | Dư Nợ | Dư Có | Mã đối tượng | Tên đối tượng | Mã khoản mục CP | Tên khoản mục CP | Mã công trình | Tên công trình | Mã thống kê | Tên thống kê | Mã đơn vị | Tên đơn vị
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

#### Sheet: Data Rev

- Rows: 352
- Columns: 32
- Header row used: 3
- Columns:
  - `Items` -> `items`
  - `Unit` -> `unit`
  - `Y2026` -> `y2026`
  - `(%)` -> `(%)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
  - `Note` -> `note`
  - `Y2025` -> `y2025`
  - `% Growth vs 2025` -> `% growth vs 2025`
  - `Plan Y2026` -> `plan y2026`
  - `% KH 2026` -> `% kh 2026`
  - `Plan Month N` -> `plan month n`
  - `% Plan month N` -> `% plan month n`
  - `Plan Q2` -> `plan q2`
  - `% Plan Q2` -> `% plan q2`
  - `Plan YTD` -> `plan ytd`
  - `%` -> `%`
- Preview first 10 rows:

```text
SAVVYCOM REVENUE REPORT - YEAR 2026 |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 
1000000 |  | True |  |  | -0.107599134122659 | 0.34880190844355446 | -0.02578128900716072 | 0.14125205765802917 | -0.12863645146283526 | -0.23046862174093324 | -0.3045295090309771 | -0.04212874330052203 | -0.1141747808620494 | -0.14952353089847956 | -0.12445125700594233 |  |  |  | 
Items | Unit | Y2026 | (%) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Note | Y2025 | % Growth vs 2025 | Plan Y2026
Rev Dev with JSV |  | 73757 |  | 7363 | 6533 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 |  |  | 0 | -
Total (incl JSV) |  | 75433 |  | 7396 | 6655 | 8960 | 9082 | 10051 | 8589 | 6453 | 4348 | 4170 | 3619 | 3085 | 3025 |  |  | - | Total
Dev | Tr.VND | 73676 | 1 | 7312 | 6503 | 8682 | 8568 | 9934 | 8438 | 6302 | 4286 | 4108 | 3557 | 3023 | 2963 | . | 104304 | -0.2936 | 198005
DHN |  | 62510 | 0.8484 | 6510 | 5409 | 7258 | 7299 | 8085 | 7045 | 5372 | 3653 | 3490 | 3039 | 2702 | 2648 |  |  |  | 84819
DDN |  | 6618 | 0.0898 | 304 | 848 | 1029 | 874 | 1224 | 914 | 539 | 261 | 255 | 136 | 129 | 106 |  |  |  | 45819
DDX |  | 2618 | 0.0355 | 499 | 222 | 215 | 239 | 442 | 278 | 181 | 181 | 181 | 181 | - | - |  |  |  | 26868
BFSI |  | 1929 | 0.0262 | - | 24 | 180 | 156 | 183 | 201 | 210 | 192 | 183 | 201 | 192 | 210 |  |  |  | 40500
```

#### Sheet: Data HC

- Rows: 6
- Columns: 30
- Header row used: 1
- Data HC Cost center source column: `T04`
- Columns:
  - `T04` -> `t04`
  - `Y2026` -> `y2026`
  - `HN` -> `hn`
  - `DN` -> `dn`
  - `DX` -> `dx`
  - `BFSI` -> `bfsi`
  - `Internal` -> `internal`
  - `DRM` -> `drm`
  - `PQA` -> `pqa`
  - `DEV` -> `dev`
  - `MKT` -> `mkt`
  - `REV` -> `rev`
  - `TPC` -> `tpc`
  - `SHK` -> `shk`
  - `ANU` -> `anu`
  - `VNX` -> `vnx`
  - `IML` -> `iml`
  - `JPN` -> `jpn`
  - `SBC` -> `sbc`
  - `SJP` -> `sjp`
  - `STH` -> `sth`
  - `SKOR` -> `skor`
  - `BOD` -> `bod`
  - `ACC` -> `acc`
  - `ADM` -> `adm`
  - `HRM` -> `hrm`
  - `TA` -> `ta`
  - `IOD` -> `iod`
  - `SAV` -> `sav`
  - `JSV` -> `jsv`
- Preview first 10 rows:

```text
T04 | Y2026 | HN | DN | DX | BFSI | Internal | DRM | PQA | DEV | MKT | REV | TPC | SHK | ANU | VNX | IML | JPN | SBC | SJP
Total MM | 154 | 45.25 | 20.5 | 10 | 6 | 0 | 4.25 | 0 | 1.5 | 6 | 1.75 | 7 | 8 | 3 | 2 | 3 | 1 | 2.75 | 0
Delivery | 87.5 | 45.25 | 20.5 | 10 | 6 | 0 | 4.25 | 0 | 1.5 |  |  |  |  |  |  |  |  |  | 
Sale | 43.5 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 6 | 1.75 | 7 | 8 | 3 | 2 | 3 | 1 | 2.75 | 0
Support | 23 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  |  | 0 | 0
Intern | 25 | 0 | 7 | 2 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0
```

#### Sheet: Data Plan

- Rows: 42
- Columns: 24
- Header row used: 3
- Columns:
  - `Y.2026` -> `y.2026`
  - `Service` -> `service`
  - `Company` -> `company`
  - `Khối` -> `khối`
  - `Department` -> `department`
  - `EXP/REV bộ phận` -> `exp/rev bộ phận`
  - `PnL bộ phận (BOD review)` -> `pnl bộ phận (bod review)`
  - `EXP/REV Total` -> `exp/rev total`
  - `EXP (m.VND)` -> `exp (m.vnd)`
  - `REV (m.VND)` -> `rev (m.vnd)`
  - `PnL Y2025` -> `pnl y2025`
  - `Diff (vs 2024)` -> `diff (vs 2024)`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  | Y.2026 |  |  |  |  |  |  |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Y.2026 | Service | Company | Khối | Department |  |  | EXP/REV bộ phận | PnL bộ phận (BOD review) | EXP/REV Total | EXP (m.VND) | REV (m.VND) | PnL Y2025 | Diff (vs 2024) |  |  |  |  |  | 
 |  |  |  |  |  |  |  |  | Y.2026 |  |  | Y.2025 |  |  |  |  |  |  | 
SVC | Software | SOL | Software | Software |  |  |  |  | 0.78821258295468 | 186656.75067950666 | 198919.0235 | 0.8065409674127325 |  |  |  |  |  |  | 
 |  |  | DEV | Total |  |  |  | 0.55 | 0.5638428587751437 |  |  | 0.607 | -0.043157141224856255 |  |  |  |  |  | 
 |  |  |  | DEV HN |  |  | 0.5395530046963543 | 0.5 | 0.23006391446685 | 45764.08920833333 | 84818.5235 | 0.5446238859586952 | -0.005070881262340898 |  |  |  |  |  | 
 |  |  |  | DEV DN |  |  | 0.5533084889291443 | 0.52 | 0.12744766465234533 | 25351.765 | 45818.5 | 0.6399877650897227 | -0.08667927616057836 |  |  |  |  |  | 
 |  |  |  | BFSI (new domain) |  |  | 0.541343621399177 | 0.55 | 0.11021779757865474 | 21924.416666666668 | 40500 |  |  |  |  |  |  |  | 
 |  |  |  | DX |  |  | 0.6272226621553524 |  | 0.08760097296576563 | 17425.5 | 27782 |  |  |  |  |  |  |  | 
```

#### Sheet: Data Y25

- Rows: 96
- Columns: 22
- Header row used: 3
- Columns:
  - `SAVVYCOM` -> `savvycom`
  - `Y2025` -> `y2025`
  - `P&L Actutal` -> `p&l actutal`
  - `P&L 2024` -> `p&l 2024`
  - `Plan Y.2025` -> `plan y.2025`
  - `P&L Plan (worst)` -> `p&l plan (worst)`
  - `%/Exp` -> `%/exp`
  - `Pnl Plan Y.25 (Base)` -> `pnl plan y.25 (base)`
  - `Jan` -> `jan`
  - `Feb` -> `feb`
  - `Mar` -> `mar`
  - `Apr` -> `apr`
  - `May` -> `may`
  - `Jun` -> `jun`
  - `Jul` -> `jul`
  - `Aug` -> `aug`
  - `Sep` -> `sep`
  - `Oct` -> `oct`
  - `Nov` -> `nov`
  - `Dec` -> `dec`
- Preview first 10 rows:

```text
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Unit: Tr.VND | 20918.164533264688 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | SAVVYCOM | Y2025 | P&L Actutal | P&L 2024 | Plan Y.2025 | P&L Plan (worst) | %/Exp | Pnl Plan Y.25 (Base) | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
 | Margin | 0.1955667651584168 |  |  |  |  |  |  | -0.15551575878430762 | -0.09257420645641186 | 0.20633819207459209 | 0.13982875157887756 | 0.05700403409569055 | 0.2512059053302526 | 0.29331112784229263 | 0.1978044493548375 | 0.17651199192880573 | 0.2830233182303144 | 0.24915933417308403
 | Net Profit before tax | 20917.164533264662 | 0.1955667651584168 | 0.11132129363648201 | 24917.068576166726 | 0.8394713234153078 |  |  | -911.693880599998 | -422.29509659999985 | 1811.4765340000004 | 1053.8893006500002 | 503.9726654400001 | 2732.417034230003 | 3131.9762231000004 | 1596.5394103265999 | 1612.1463561229984 | 3124.905110713202 | 2031.6839586618535
 | Expense/Revenue | 0.826594336386893 |  |  | 0.830273062445563 |  |  |  | 1.1546626877965573 | 1.087239490369491 | 0.7923232244755245 | 0.8819266562757064 | 0.9497771961950006 | 0.7622135084353833 | 0.7139243761846787 | 0.812883128314614 | 0.8372020343121104 | 0.7338163179547023 | 0.769352777809221
 | Revenue | 106956.64223070281 | 1 | 1 | 146806.80000000002 | 1 |  |  | 6449 | 6739 | 8580 | 7537 | 8841 | 10877.200640000001 | 10678 | 8071.3018111266 | 9133.353142222999 | 11041.1577754532 | 8154.1555142
 | Offshore | 103674.8015007028 | 0.9693161578228946 | 0.9875531036645389 | 139423.80000000002 | 0.9497094140053458 |  |  | 6449 | 6722 | 8417 | 7469 | 8701.80832 | 10614.093760000002 | 10274 | 7486.5818111266 | 8535.473142223 | 10693.2141384532 | 7922.8355142
 | SKOR | 107.40792 | 0.0010042192589434866 |  | 3183 | 0.02168155698509878 |  |  | 0 | 0 | 0 | 0 | 37.19168 | -1.8937600000000003 | 18 | 18 | 18 | 18.11 | 0
```

### FR_Mapping_Ordered.xlsx

- Size: 7511 bytes
- Type: unknown
- Sheets: Mapping

#### Sheet: Mapping

- Rows: 52
- Columns: 8
- Header row used: 1
- Columns:
  - `Level 1` -> `level 1`
  - `Level1_Order` -> `level1_order`
  - `Level 2` -> `level 2`
  - `Level2_Order` -> `level2_order`
  - `Level 3` -> `level 3`
  - `Level3_Order` -> `level3_order`
  - `Level 4` -> `level 4`
  - `Level4_Order` -> `level4_order`
- Preview first 10 rows:

```text
Level 1 | Level1_Order | Level 2 | Level2_Order | Level 3 | Level3_Order | Level 4 | Level4_Order |  |  |  |  |  |  |  |  |  |  |  | 
Margin | 01 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Net Profit before tax | 02 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 03 | DHN | 0301 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 03 | DDN | 0302 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 03 | DDX | 0303 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 03 | BFSI | 0304 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 03 | JSV | 0305 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 04 | Expense | 0401 | Salary+overhead | 040101 | Salary | 04010101 |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 04 | Expense | 0401 | Salary+overhead | 040101 | Overhead Cost | 04010102 |  |  |  |  |  |  |  |  |  |  |  | 
```

### plan_data_2026.xlsx

- Size: 9660 bytes
- Type: unknown
- Sheets: Plan Data 2026
- Warnings:
  - plan_data_2026.xlsx: confirm expected plan sheet name(s); report includes discovered sheets only.

#### Sheet: Plan Data 2026

- Rows: 13
- Columns: 6
- Header row used: 1
- Columns:
  - `Year` -> `year`
  - `Month` -> `month`
  - `Plan REV month` -> `plan rev month`
  - `Plan REV YTD` -> `plan rev ytd`
  - `Plan PnL month` -> `plan pnl month`
  - `Plan PnL YTD` -> `plan pnl ytd`
- Preview first 10 rows:

```text
Year | Month | Plan REV month | Plan REV YTD | Plan PnL month | Plan PnL YTD |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 1 | 7771 | 7771 | 0.94 | 0.94 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 2 | 7656 | 15427 | 0.94 | 0.94 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 3 | 11415 | 26842 | 0.87 | 0.91 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 4 | 13667 | 40510 | 0.89 | 0.9 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 5 | 16450 | 56960 | 0.71 | 0.85 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 6 | 18910 | 75870 | 0.66 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 7 | 19191 | 95061 | 0.77 | 0.79 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 8 | 20548 | 115609 | 0.66 | 0.77 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
2026 | 9 | 22601 | 138210 | 0.68 | 0.76 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
```

### pnl_by_bu_mapping_ordered.xlsx

- Size: 13294 bytes
- Type: unknown
- Sheets: Mapping

#### Sheet: Mapping

- Rows: 70
- Columns: 8
- Header row used: 1
- Columns:
  - `Level 1` -> `level 1`
  - `Level1_Order` -> `level1_order`
  - `Level 2` -> `level 2`
  - `Level2_Order` -> `level2_order`
  - `Level 3` -> `level 3`
  - `Level3_Order` -> `level3_order`
  - `Level 4` -> `level 4`
  - `Level4_Order` -> `level4_order`
- Preview first 10 rows:

```text
Level 1 | Level1_Order | Level 2 | Level2_Order | Level 3 | Level3_Order | Level 4 | Level4_Order |  |  |  |  |  |  |  |  |  |  |  | 
Margin | 01 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Net Profit before tax | 02 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Expense/Revenue | 03 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 04 | Customer | 0401 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Revenue | 04 | JSV | 0402 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 05 | Delivery | 0501 | Salary+overhead | 050101 | Salary | 05010101 |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 05 | Delivery | 0501 | Salary+overhead | 050101 | Overhead Cost | 05010102 |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 05 | Delivery | 0501 | Soft salary | 050102 |  |  |  |  |  |  |  |  |  |  |  |  |  | 
Expense | 05 | Delivery | 0501 | Biz trip | 050103 | Allowance | 05010301 |  |  |  |  |  |  |  |  |  |  |  | 
```

## Warnings

- Financial report YTD 2026.01 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2
- Financial report YTD 2026.02 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2
- Financial report YTD 2026.03 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2
- Financial report YTD 2026.04 v1.1.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2
- Financial report YTD 2026.05 v0.2.xlsx / Data exp: missing expected columns after soft normalization: Phát sinh Nợ_1, Phát sinh Có_2
- plan_data_2026.xlsx: confirm expected plan sheet name(s); report includes discovered sheets only.
