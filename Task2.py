import csv
import json
with open("Orders.json","r",encoding="utf-8") as k:
    data= json.load(k)
#isinstance ka matlab hai ki data sach me ek dictionary hai bhi ya nahi.
orders= data.get("Orders",[]) if isinstance(data,dict) else []

rows=[]
for order in orders:
    student = order.get("student","")
    items = order.get("items","")

    if not items:
        items= [{}]
    for item in items:
        rows.append({
            "order_id":order.get("order_id",""),
            "student_name":str(student.get("name","")),
            "item_title":str(item.get("title","")),
            "price":item.get("price",0)
        })
fieldnames = ["order_id","student_name","item_title","price"]
with open("Orders.csv","w",newline="",encoding="utf-8") as file:
    writer = csv.DictWriter(file,fieldnames=fieldnames,delimiter="|")
    writer.writeheader()
    writer.writerows(rows)
    