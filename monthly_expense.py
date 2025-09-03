
import pandas as pd
import os,re
import sys


def add_expense():
    print("Enter date in this format dd-mm-yyyy :")
    date = input()
    validate_ddmmyyyy(date)
    print("Enter the category : EX : (Food , Rent , Fees , Misc)")
    category = input()
    print("Enter amount spended : ")
    amount = input()
    print("Enter description :")
    desc = input()
    dataset = [date,category,amount,desc]
    check_excel_exist_or_create_one("./expense_sheet.xlsx")
    df_old_exp = pd.read_excel("./expense_sheet.xlsx")   
    index_list = df_old_exp.index.to_list()
    df_new_exp = pd.DataFrame([dataset],columns=["Date", "Category", "Amount", "Description"])
    df_new_exp["Date"] = pd.to_datetime(df_new_exp["Date"])
    print(df_new_exp.head())
    print("Added expense date:",date," Category :",category," Amount :",amount," Description :",desc)
    df_combined = pd.concat([df_old_exp,df_new_exp])
    print(df_combined.head())
    df_combined.to_excel("./expense_sheet.xlsx",index=False)
    
    


def validate_ddmmyyyy(date_string):
    """
    Validates if a string matches the DD/MM/YYYY date format.
    """
    pattern = r"^\d{2}-\d{2}-\d{4}$"
    if re.match(pattern, date_string):
        return True
    else:
        sys.exit("Incorrect date format !")
        return False
    
    
        
def check_excel_exist_or_create_one(file_path):
    if os.path.exists(file_path):
        print(f"The file '{file_path}' exists.")
    else:
        print(f"The file '{file_path}' does not exist. So creating new one!")
        df = pd.DataFrame()
        df.to_excel("expense_sheet.xlsx",index=False)


        
def get_monthly_report():
    print("Enter month Number (eg: 1 for jan, 2 for feb) :")
    req_month = input()
    df_exp = pd.read_excel("./expense_sheet.xlsx")
    req_month_exp = df_exp[df_exp["Date"].dt.month == int(req_month)]
    print(req_month_exp.head())
    
    
    
    
def get_exp_based_on_category():
    print("Select the category to get expense !")
    df_exp = pd.read_excel("./expense_sheet.xlsx")
    unique_categories = df_exp["Category"].unique()
    categories_str = ""
    for index,cat in enumerate(unique_categories):
        categories_str = categories_str + str(index+1) +"." +cat + " "        
    print(categories_str)    
    userInput = input()
    
    exp_on_category = df_exp[df_exp["Category"]== unique_categories[int(userInput)-1]]
    print(exp_on_category.head())


def defaultRes():
    print("INVALID INPUT !!")



def main():
    print("Welcome to expense calculator !")
    print("Select a options from below : ")
    print("1.Add a expense")
    print("2.Get monthly expense report")
    print("3.Get expense based on category")
    userInput = input()
    
    selected={
        "1":add_expense,
        "2":get_monthly_report,
        "3":get_exp_based_on_category
    }
    
    selected.get(userInput,defaultRes)()
    
main()    