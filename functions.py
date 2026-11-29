import pandas as pd

from pathlib import Path
base_dir = Path(__file__).resolve().parent

# Function to calculate chargeable income

def calculate_chargeable_income(annual_income, total_tax_relief):

    """
    Calculate chargeable income by deducting
    total tax relief from annual income.
    """

    # Validate input
    if annual_income < 0 or total_tax_relief < 0:
        raise ValueError("Income and tax relief cannot be negative.")

    # Calculate chargeable income
    chargeable_income = annual_income - total_tax_relief

    # Ensure chargeable income is not negative
    if chargeable_income < 0:
        chargeable_income = 0

    return chargeable_income

# Calculate tax before rebate

def calculate_tax(chargeable_income):


    """
    Calculate income tax using YA 2026
    proggressive tax rates.
    """

    tax_brackets = [
        (5000, 0.00),
        (20000, 0.01),
        (35000, 0.03),
        (50000, 0.06),
        (70000, 0.11),
        (100000, 0.19),
        (400000, 0.25),
        (600000, 0.26),
        (2000000, 0.28),
        (float("inf"),0.30)
    ]

    tax=0
    previous_limit = 0

    for upper_limit, rate in tax_brackets:
        if chargeable_income > previous_limit:
            taxable_amount = min(
                chargeable_income, upper_limit
            ) - previous_limit

            tax= tax +(taxable_amount * rate)

            previous_limit = upper_limit

        else:
            break
    return tax               

# Function to calculate individual tax rebate

def calculate_tax_rebate(chargeable_income, tax_before_rebate):

    """
    Calculate applicable individual tax rebate.
    Maximum rebate is RM 400.
    """

    if chargeable_income <= 35000:
        tax_rebate = min(400, tax_before_rebate)
    else:
        tax_rebate=0

    return tax_rebate   

# Function to calculate final tax payable
#
def calculate_final_tax(tax_before_rebate, tax_rebate):

    """
    Calculate final tax payable after deducting
    the applicable tax rebate.
    """
    final_tax = tax_before_rebate - tax_rebate

    #Ensure final tax is not negative

    if final_tax < 0:
        final_tax = 0

    return final_tax       

#function register new user

def register_user(user_id, ic_number):

    """
    Register a new user and save information
    into user.csv.
    """ 

    #validateUsr ID
    if user_id.strip() =="":
        print("User ID cannot be empty.")
        return False
    
    #validate IC Number
    if len(ic_number) !=12 or not ic_number.isdigit():
        print("IC number must contain exactly 12 digits.")
        return False

    #Check existing users
    try:
        users_df = pd.read_csv(
            base_dir/"users.csv",
            dtype={"User_ID":str, "IC_Number":str}
        )
    except (FileNotFoundError, pd.errors.EmptyDataError):
        users_df = pd.DataFrame(
            columns=["User_ID", "IC_Number"]
        )              

    #Check duplicate user ID
    if user_id in users_df["User_ID"].values:
        print("User ID already exists.")
        return False

    #store user information in a new dictionary
    new_user = {
        "User_ID": user_id,
        "IC_Number": ic_number
    }

    #convert dictionary into DataFrame
    new_user_df = pd.DataFrame([new_user])

    #Add new user without deleting previous records
    users_df = pd.concat(
        [users_df, new_user_df],
        ignore_index= True
    )

    #save into CSV
    users_df.to_csv(base_dir/"users.csv", index=False)

    print("Registration Successful !!")

    return True

#function login user

def login_user(user_id,password):

    """
    Aunthenticate user using User ID
    and look four digits of IC number.
    """ 

    try:
        users_df = pd.read_csv(
            base_dir/"users.csv",
            dtype={"User_ID":str, "IC_Number":str}
        )

    except (FileNotFoundError, pd.errors.EmptyDataError):
        print("No registered users found.")
        return False

    #check whether user ID exists
    user = users_df[users_df["User_ID"] == user_id]

    if user .empty:
        print ("User ID not found.")
        return False

    #Get last four digits of IC Number
    registered_ic = str(user.iloc[0]["IC_Number"])
    correct_password = registered_ic[-4:]

    #verify password
    if password == correct_password:
        print("Login successful!!")
        return True

    else:
        print("Incorrect Password.")
        return False

#Function to save tax records

def save_tax_record(user_id, annual_income, total_tax_relief,
                    chargeable_income, tax_before_rebate,
                    tax_rebate, final_tax, test_case_id=""):
    """
    Save tax calculation records into tax_records.csv.
    """

    #Create a dictionary to store tax information
    new_record = {
        "User_ID" : user_id,
        "Test_Case_ID" : test_case_id,
        "Year_of_Assessment" : 2026,
        "Annual_Income" : annual_income,
        "Total_Tax_Relief" : total_tax_relief,
        "Chargeable_Income" : chargeable_income,
        "Tax_Before_Rebate" : tax_before_rebate,
        "Tax_Rebate" : tax_rebate,
        "Final_Tax_Payable" : final_tax
    }

    #Store dictionary inside a list
    records_list = [new_record]

    #Convert list of dictionaries into Dataframe
    new_record_df = pd.DataFrame(records_list)

    #Define csv columns
    columns = [
        "User_ID",
        "Test_Case_ID",
        "Year_of_Assessment",
        "Annual_Income",
        "Total_Tax_Relief",
        "Chargeable_Income",
        "Tax_Before_Rebate",
        "Tax_Rebate",
        "Final_Tax_Payable"
    ]

    #Read existing tax records
    try:
        existing_df = pd.read_csv(base_dir/"tax_records.csv")

        #Clean column names
        existing_df.columns = existing_df.columns.str.strip()

        #Ensure all required columns exist
        for col in columns:
            if col not in existing_df.columns:
                existing_df[col] = ""

        #keep only required columns
        existing_df = existing_df[columns]        

    except (FileNotFoundError, pd.errors.EmptyDataError):
        existing_df = pd.DataFrame(columns=columns)

    #Combine old and new records
    updated_df = pd.concat(
        [existing_df, new_record_df],
        ignore_index=True
    )        

    #Replace missing values with empty strings
    updated_df["Test_Case_ID"] = (
        updated_df["Test_Case_ID"].fillna("").astype(str)
    )

    #Remove duplicate records
    updated_df=updated_df.drop_duplicates(
        subset=columns,
        keep="last"
    )

    #Save records into CSV
    updated_df.to_csv(base_dir/"tax_records.csv", index = False)

    print("\nTax record saved succesfully!")

    return updated_df


#Function to retrieve tax record

def retrieve_tax_records(user_id):

    """
    Retrieve and display tax records
    belongs to a specific user.
    """

    #Read tax records from CSV
    try:
        records_df= pd.read_csv(base_dir/"tax_records.csv")

    except (FileNotFoundError,pd.errors.EmptyDataError):
        print("No tax records found.")
        return None

    #Check whether user id column exists
    if "User_ID" not in records_df.columns:
        print("Invalid tax records file")
        return None

    #Filter records based on user ID
    user_records= records_df[
        records_df["User_ID"].astype(str).str.strip() == user_id.strip()
    ]    

    #Check whether records exist
    if user_records.empty:
        print("No tax records found for this user.")
        return None

    #Display tax records
    print("\n==========YOUR TAX RECORDS==========")

    print(user_records.to_string(index=False))

    print("======================================")

    return user_records   

 
# Function to run five tax calculation test cases

def run_tax_test_cases():

    # Store test cases in a list of dictionaries
    test_cases = [
        {"Test_Case_ID": "T01", "Annual_Income": 9000, "Total_Tax_Relief": 9000},
        {"Test_Case_ID": "T02", "Annual_Income": 40000, "Total_Tax_Relief": 9000},
        {"Test_Case_ID": "T03", "Annual_Income": 65000, "Total_Tax_Relief": 14000},
        {"Test_Case_ID": "T04", "Annual_Income": 120000, "Total_Tax_Relief": 18000},
        {"Test_Case_ID": "T05", "Annual_Income": 83000, "Total_Tax_Relief": 12000}
    ]

    # Convert list of dictionaries into DataFrame
    test_df = pd.DataFrame(test_cases)

    print("\n========== TAX TEST CASES ==========")

    # Process each test case
    for index, case in test_df.iterrows():

        test_case_id = case["Test_Case_ID"]
        annual_income = case["Annual_Income"]
        total_tax_relief = case["Total_Tax_Relief"]

        # Step 1: Calculate chargeable income
        chargeable_income = calculate_chargeable_income(
            annual_income, total_tax_relief
        )

        # Step 2: Calculate tax before rebate
        tax_before_rebate = calculate_tax(chargeable_income)

        # Step 3: Calculate tax rebate
        tax_rebate = calculate_tax_rebate(
            chargeable_income, tax_before_rebate
        )

        # Step 4: Calculate final tax
        final_tax = calculate_final_tax(
            tax_before_rebate, tax_rebate
        )

        # Save test case into CSV
        save_tax_record(
            "TEST",
            annual_income,
            total_tax_relief,
            chargeable_income,
            tax_before_rebate,
            tax_rebate,
            final_tax,
            test_case_id
        )

        # Display results
        print(f"\nTest Case: {test_case_id}")
        print(f"Chargeable Income: RM {chargeable_income:,.2f}")
        print(f"Tax Before Rebate: RM {tax_before_rebate:,.2f}")
        print(f"Tax Rebate: RM {tax_rebate:,.2f}")
        print(f"Final Tax Payable: RM {final_tax:,.2f}")

    print("\nAll five test cases completed!")
    
