class  BankAccount():
    def __init__(self,accNo,balence):
        self.accNo=accNo
        self.balence=balence
    def credit(self):
        amt=int(input("Enter the ammount to be credited"))
        self.balence=self.balence + amt    
        print(self.balence)
    def debit(self):
            damt=int(input("Enter the ammount to be debited"))
            self.balence=self.balence-damt    
            print(self.balence)
    def delAcc(self):
         del self
         print("Acount was deleted sucessfully")
    @staticmethod
    def bankname():
        print("ICICI")     
                 
    
b1=BankAccount(123,10000)
#b1.credit()
#b1.debit()
#b1.delAcc()
b1.bankname()