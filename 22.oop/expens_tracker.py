class Expensetracker:

    amount:int
    cateogary=str
    date:str
    description:str
    transactions=list

    def __init__(self,name,cateogary,date,description):

        self.name=name
        self.cateogary=cateogary
        self.date=date
        self.description=description
        self.transactions=list()

    def display_attrs(self):
        print(self.name,self.cateogary,self.date,self.description)


    def add_transactions(self,id=None,payment=None,method=None):
        self.transactions.append({id:id,"payment":payment,"method":method})

    def list_transaction(self):
        print(self.transactions)
    
    def summary(self):
        all_transactions=[tr["payment"] for tr in self.transactions]
        print("total payment",sum(all_transactions))


        transaction_summary={}

        for tr in self.transactions:

            method=tr["method"]

            payment=tr["payment"]


            if tr["method"] in transaction_summary:
                transaction_summary[method]+=payment

            else:
                transaction_summary[method]=payment
        print("transaction_summary",transaction_summary)

expense_instance=Expensetracker("riya","food","16-6-26","breakfast")


expense_instance.display_attrs()
expense_instance.add_transactions(id=100,payment=400,method="upi")
expense_instance.add_transactions(id=100,payment=600,method="cash")
expense_instance.add_transactions(id=100,payment=238,method="cash")
expense_instance.add_transactions(id=100,payment=332,method="upi")

expense_instance.list_transaction()
expense_instance.summary()


expense_instance1=Expensetracker("reshma","travel","16-6-26","mumbai")
expense_instance1.display_attrs()
expense_instance1.add_transactions(id=200,payment=70,method="upi")
expense_instance1.add_transactions(id=200,payment=800,method="cash")
expense_instance1.add_transactions(id=200,payment=545,method="upi")
expense_instance1.add_transactions(id=200,payment=567,method="upi")

expense_instance1.list_transaction()
expense_instance1.summary()
