# Nested JSON to Flat CSV('Task2.py)
Extracts nested 'students' and 'items' fields from "Orders.json" into a flat "Orders.csv" table using python's csv and json modules.
## Files
- 'Task2.py' - Read JSON, check 'isinstance(data,dict)', handles empty/missing 'items', and writes CSV.
- 'Orders.json'- Sample nested json input data.
- 'Orders.csv'- Generated output table("Order_id","Student_name","item_title","price").
## How to run
1.Open the 'JSON Files' folder in VS code and command prompt.
2.Run 'Task2.py'.
3.Verify the output in  'Ordres.csv'.
## Edge Cases Handled
- Guards against non-dict JSON payloads with 'isinstance(data,dict)'.
- Uses 'items = [{}]' fallback when 'items' is empty.
- Writes headers and rows cleanly using 'csv.DictWriter'.
