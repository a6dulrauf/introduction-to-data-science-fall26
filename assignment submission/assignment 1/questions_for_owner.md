# Questions for the shop owner

The cleaned file is usable for counts, city and category totals, and any order that has a quantity, price and date. These are the points I could not settle from `orders.csv` alone, so I have not guessed any of them.

1. **What happened to order 1040?** The row stops after unit_price, so its date and status are blank. Is it a completed Rs 400 grocery order, an abandoned cart, or a cut-off export? Should it count in sales?
2. **What is the quantity on order 1054?** It reads `2o`. Is that 2, 20, or a typo? At Rs 3,350 a unit, two is plausible for fashion and twenty is not.
3. **Can you send the source records for orders 1023, 1077 and 1140?** Their prices are `?`, blank and `?`. I set them to missing rather than invent a price, so they will have no revenue in the report.
4. **What do the five blank order dates mean?** Orders 1012, 1040, 1099, 1150 and 1171 have no date. Are they old, new or failed exports, and which month should they be counted in?
5. **What does `status` mean, and why is order 1040 blank?** Every other order says `completed`. Are there cancelled, returned or pending orders that this extract leaves out? If not, should we stop exporting the column?
6. **Are `KHI`, `karachi` and `Karachi` all the same city?** I treated them as Karachi. Is there any other spelling, branch or delivery area that should stay separate?
7. **Are C056 and C060 correct?** Customer ids run from C001 to C060, but C056 never appears and C060 appears once. Did a customer close, did a new one join, or is one id a typo?
8. **Are the two same-day pairs separate orders?** C042 placed orders 1090 and 1130 on 2026-03-27, and C051 placed 1002 and 1132 on 2026-05-04. The quantities and prices differ. Were these two baskets, a split shipment, or a double entry? I kept both and flagged them.
9. **What does `unexpected` mean on order 1121?** It was an extra field after notes. Is it a delivery instruction, an internal comment, or a corrupted export?
10. **Is unit_price in PKR, and does it include tax and delivery?** Also, are the fourteen Electronics prices between Rs 7,150 and Rs 8,850 correct? They are normal for that category but worth confirming.
11. **Is this the latest extract?** The file covers 2026-03-01 to 2026-06-29. If the next report covers a later month, should we wait for a newer export, or is this the period the report should describe?
12. **Which questions should the report answer?** Revenue by city, orders by category, average order value, or the share of orders with missing prices? The cleaning choices are safe for all of these, but the owner should confirm the definitions before the numbers are published.
