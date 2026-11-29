# Weekly oil stock review

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Independent ServiceNow portfolio app for an illustrative Indian SERVO lubricant dealer.

> **Not affiliated with or endorsed by Indian Oil Corporation.** SERVO is a trademark of Indian Oil Corporation Ltd; the brand and product grade are named only to make the example concrete. All prices, stock counts and sales history are invented.

**How it is built:** one Global UI Page (`u_servo_weekly_stock_review`) containing the HTML and JavaScript calculation, which runs in the browser. It has no custom table, so nothing is stored until the owner opens a native Task from the result. The Task holds a draft purchase review for a buyer to check.

The owner reviews one SKU, pack size and seven-day window at a time. This tool answers two questions: how 

![SERVO Stock Planner infographic showing a four-carton order estimated at INR 19,200](exec-7e3977c8-d36b-4690-897d-a92882b31df2.png)many supplier cartons would cover the week, and how much cash would they require? It assumes a replenishment can arrive before the shortage. For an earlier shortage, call the supplier to confirm timing before approving.

## Try it locally
Open index.html with planner.js in the same folder. The example calculates immediately. Change usable shelf stock from 8 to 30 and click Calculate stock review. The purchase suggestion drops to zero. Form edits are temporary. Record approved reviews in ServiceNow.

## Install in a personal developer instance
1. Sign in as admin. In All, open System UI > UI Pages (or enter sys_ui_page.list in the navigator).
2. From the UI Pages list header menu choose Import XML. Select servo-ui-page.xml and upload. This is one Global UI Page record, not a retrieved update set. Reimporting updates the same page; preserve local edits before reimporting.
3. Open the page named u_servo_weekly_stock_review and click Try It. Alternatively open /u_servo_weekly_stock_review.do on that instance. Verify the initial result against the example below.
4. Replace the sample observations and current stock with the shop's counts. Include only stock physically usable and receipts confirmed to arrive before the expected sales. Exclude damaged packs and late receipts. Record customer requests that could not be filled; using only invoiced packs understates demand when shelves are empty.
5. Calculate. If a shortage appears, click Open purchase review task. A native Task form opens with a draft summary. Search existing tasks for the same SKU and week before submitting. Assign the review to the buyer, check the figures, then submit. The buyer can adjust or reject the quantity after checking supplier delivery, cash available and existing orders. The app does not send a supplier order. Native Task access depends on instance permissions.
6. For an initial pilot, use the developer instance with invented data. Production access, duplicate enforcement, deployment approval, invoice integration and supplier ordering are outside this prototype.

## Worked example
Twelve synthetic weeks of advance bookings and total requested packs sit in the editable history. At 10 booked packs, forecast demand is 24. Add 4 safety packs and subtract 8 usable plus 6 inbound: 14 short. With 4 packs per carton, round up to 4 cartons, or 16 packs. At INR 1,200 per pack this needs INR 19,200. This is purchase cost before taxes or delivery, not savings. Pack size, price, bookings and shop inventory are assumptions. IndianOil documents the product grade: https://iocl.com/downloads/lubes/SERVO%20Tractor%20Oil.pdf

## Why use regression?
Compare a straight-line forecast using advance bookings with a four-week moving average. For each of the last four weeks fit on earlier weeks only. Select the method with lower average absolute error; ties and bookings outside the historical range use the moving average. Demand always covers firm bookings. In the constructed example regression error is 0 packs and baseline error is 3.375 packs. The data was made linear to demonstrate the calculation. These four validation weeks select the method and do not independently establish performance.

Welc and Rodriguez Esquerdo, Applied Regression Analysis for Business, section 6.5 on extrapolation informed the range check. No coefficients were borrowed from the book. To test actual value, log each forecast before the week starts, then compare against actual requested packs on new weeks. Track unfilled packs, cash committed to purchases and average error by SKU. Run the same comparison on the moving-average baseline before expanding.

## Reproduce
Run node verify.cjs for the example, coverage-without-purchase, zero variance, out-of-range bookings and invalid-input checks. Run python build.py to rebuild the ServiceNow XML and verify that its embedded HTML survives the XML round trip. Live-verified on a ServiceNow developer instance on 29 November 2026: see [evidence/LIVE_VERIFICATION.md](evidence/LIVE_VERIFICATION.md). Task submission itself was not tested, so no task record was created.

## Screenshots (real ServiceNow instance)

![Worked example: review 4 cartons for INR 19,200](evidence/screenshots/01-servicenow-example-4-cartons.jpg)

![Shelf stock 30: stock covers this week](evidence/screenshots/02-servicenow-stock-covers-week.jpg)

![Purchase review task opened as an unsaved draft](evidence/screenshots/03-servicenow-purchase-review-task-draft.jpg)

Author: [servicenowjyo](https://github.com/servicenowjyo)
