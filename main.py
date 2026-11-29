#Import function from functions.py

from functions import (
    register_user,
    login_user,
    calculate_chargeable_income,
    calculate_tax,
    calculate_tax_rebate,
    calculate_final_tax,
    save_tax_record,
    retrieve_tax_records,
    run_tax_test_cases
)

#Main menu Function

def main():

    while True:

        print("\n=======================")
        print(" MALAYSIAN TAX INPUT PROGRAM ")
        print("========================")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        print("4. Run Tax Test Cases")
        print("========================")


        choice = input("Enter your choice (1-4):")

        #option 1: Registration
        if choice == "1":

            print("\n--- USER REGISTRATION ---")

            user_id = input("Enter User ID :")
            ic_number = input("Enter IC Number (12 Digits) :")

            register_user(user_id, ic_number)


        #option 2: Login
        elif choice == "2":

            print("\n---USER LOGIN---")

            user_id= input("Enter User ID :")
            password = input("Enter Password (last 4 digits of IC):")

            login_result= login_user(user_id,password)

            if login_result :
                print("Welcome To Malaysian Tax calculation!")

                print("\n---TAX CALCULATOR ---")

                try:
                    annual_income = float(
                        input("Enter Annual Income(RM):")
                    )

                    total_tax_relief = float(
                        input("Enter Total Tax Relief(RM):")
                    )

                    #Validate Input
                    if annual_income < 0 or total_tax_relief < 0 :
                        print("Income and tax relief cannot be negative")
           

                    else:
                        # Step 1: Calculate chargeable income
                        chargeable_income = calculate_chargeable_income(
                        annual_income, total_tax_relief
                        )

                        #Step 2 : Calculate tax before rebate
                        tax_before_rebate = calculate_tax(
                            chargeable_income
                        )

                        #Step 3 : Calculate tax rebate
                        tax_rebate = calculate_tax_rebate(
                            chargeable_income, tax_before_rebate
                        )

                        #Step 4 : Calculate final tax
                        final_tax = calculate_final_tax(
                            tax_before_rebate, tax_rebate
                        )

                        #Display results
                        print("\n========= TAX RESULTS =========")

                        print(f"Annual Income    : RM {annual_income:,.2f}")
                        print(f"Total Tax Relief : RM {total_tax_relief:,.2f}")
                        print(f"Chargeable Income: RM {chargeable_income:,.2f}")
                        print(f"Tax Before Rebate: RM {tax_before_rebate:,.2f}")
                        print(f"Tax Rebate       : RM {tax_rebate:,.2f}")
                        print(f"Final Tax Payable : RM {final_tax:,.2f}")

                        print("==============================")

                        #Step 5:Save tax record

                        save_tax_record(
                            user_id,
                            annual_income,
                            total_tax_relief,
                            chargeable_income,
                            tax_before_rebate,
                            tax_rebate,
                            final_tax
                        )

                        #Retrieve and display user's tax records
                        retrieve_tax_records(user_id)
                                

                except ValueError:
                     print("Invalid Input. Please enter numeric values.")    


        #Option 3: Exit
        elif choice == "3":

            print("\nThank You for Using Malaysian Tax Input Program !")
            print("Goodbye")
            break

        #Option 4: Run Tax Test Cases
        elif choice == "4":
            print("\n--- RUNNING TAX TEST CASES ---")

            run_tax_test_cases()

        #Invalid choice
        else:
            print("\nInvalid Choice. Please Select 1, 2 ,3 or 4.")

# Run main program

if __name__ == "__main__":
    main()            
        
