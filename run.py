import gspread
from google.oauth2.service_account import Credentials

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive"
    ]

# # CREDS = Credentials.from_service_account_file('cres.json')
# # SCOPED_CREDS = CREDS.with_scopes(SCOPE)
# # GSPREAD_CLIENT = gspread.authorize(SCOPED_CREDS)
# SHEET = GSPREAD_CLIENT.open('love_sandwiches')

# sales =SHEET.worksheet('sales')

# data = sales.get_all_values()
# print(data)

# ====================
# scope = [
#     "https://www.googleapis.com/auth/spreadsheets",
#     "https://www.googleapis.com/auth/drive"
# ]

creds = Credentials.from_service_account_file(
    "cres.json",
    scopes=scope
)

client = gspread.authorize(creds)

sheet = client.open("Love_sandwiches").sheet1
# sheet = client.open_by_key(
#     "1ZJ1imtd16FJMiQkwb1AJS5bt0fN9uwkXgYkuwwAbgF8"
# ).sheet1

# data = sheet.get_all_records()
# print(data)
  
def getuserData():
    """
    In this section, user provide the data for storing
      in the google sheets. 
    """
    print("Please Enter the Dataset")
    print("You need to input six whole numbers")
    correct-data= False

    while : 
        input_data = input("Enter the data : ")
        input_data = input_data.split(",")
        data_length=len(input_data)
        getuserData()
        if correct_data:
            break

    try:
        [int(values) for values in input_data]
        if len(input_data)!=6:
             print(f"You have submitted {data_length} data, You need to submit six data")
             correct-data = False
             return correct-data
        else :
            print("your data fetched sucessfully!")
            correct-data = True
            return correct-data
    except ValueError as e:
        print(f'Submit correct type of data.')
        correct-data = False
        return correct-data 
