import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
import requests 
import matplotlib as plt
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


st.set_page_config(layout="wide")      

conn_mysql = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="records"
)
cursor_mysql = conn_mysql.cursor()
print("MySQL connection established!")

class date:
    def q(self):
        
        
        return {
            "1": "Jan - Mar",
            "2": "Apr - Jun",
            "3": "Jul - Sep",
            "4": "Oct - Dec"
        }
class map:
    state_name_map = {
        'andaman-&-nicobar-islands': 'Andaman & Nicobar',
        'andhra-pradesh': 'Andhra Pradesh',
        'arunachal-pradesh': 'Arunachal Pradesh',
        'assam': 'Assam',
        'bihar': 'Bihar',
        'chandigarh': 'Chandigarh',
        'chhattisgarh': 'Chhattisgarh',
        'dadra-&-nagar-haveli-&-daman-&-diu': 'Dadra and Nagar Haveli and Daman and Diu',
        'delhi': 'Delhi',
        'goa': 'Goa',
        'gujarat': 'Gujarat',
        'haryana': 'Haryana',
        'himachal-pradesh': 'Himachal Pradesh',
        'jammu-&-kashmir': 'Jammu & Kashmir',
        'jharkhand': 'Jharkhand',
        'karnataka': 'Karnataka',
        'kerala': 'Kerala',
        'ladakh': 'Ladakh',
        'lakshadweep': 'Lakshadweep',
        'madhya-pradesh': 'Madhya Pradesh',
        'maharashtra': 'Maharashtra',
        'manipur': 'Manipur',
        'meghalaya': 'Meghalaya',
        'mizoram': 'Mizoram',
        'nagaland': 'Nagaland',
        'odisha': 'Odisha',
        'puducherry': 'Puducherry',
        'punjab': 'Punjab',
        'rajasthan': 'Rajasthan',
        'sikkim': 'Sikkim',
        'tamil-nadu': 'Tamil Nadu',
        'telangana': 'Telangana',
        'tripura': 'Tripura',
        'uttar-pradesh': 'Uttar Pradesh',
        'uttarakhand': 'Uttarakhand',
        'west-bengal': "West Bengal"
    }
class amount:
    def format_amount(amount):
        amount = round(float(amount))  # 👈 rounding before formatting
        if amount >= 1_00_00_000:
            return f"{round(amount / 1_00_00_000)} Cr"
        elif amount >= 1_00_000:
            return f"{round(amount / 1_00_000)} L"
        elif amount >= 1_000:
            return f"{round(amount / 1_000)} K"
        else:
            return f"{amount}"
class Transaction:
    def state(self,state,year,quater):
        
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state,year, transaction_type, sum(transaction_amount) as total_amount
        from agg_transaction_data
        where state='{state}' and year={year} and quater={quater}
        group by state, transaction_type
        order by total_amount desc;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state','year', 'Transaction type', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} transaction data")
        st.dataframe(df)
    #def q
    def t_state(self):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, sum(transaction_amount) as total_amount
        from agg_transaction_data
        group by state
        order by total_amount desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 state transaction data")
        st.dataframe(df)

        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select transaction_type, sum(transaction_amount) as total_amount
        from agg_transaction_data
        group by transaction_type
        order by total_amount desc;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['Transaction type', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top transaction payments types in India")
        st.dataframe(df)
    def district(self, state, District_name, year, quater):
        cursor_mysql.execute("USE records;")
        query = f"""
        select state, District_Name, sum(District_amount) as total_amount
        from top_transaction_district_data 
        where state=%s and District_Name=%s and year=%s and quater = %s
        group by state, District_Name
        order by total_amount desc ;
        """
        cursor_mysql.execute(query, (state, District_name, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=["state","District", "Transaction Amount"])
        df["Total Transaction Amount"] = df["Transaction Amount"].apply(amount.format_amount)
        st.header("Top Districts by Transaction Amount")
        st.dataframe(df)
    def b_district(self,year):
        cursor_mysql.execute("USE records;")
        query = f"""
        select state, District_Name, sum(District_amount) as total_amount
        from top_transaction_district_data 
        where year=%s
        group by state, District_Name
        order by total_amount desc limit 10;
        """
        cursor_mysql.execute(query, ( year,))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=["state","District", "Transaction Amount"])
        df["Total Transaction Amount"] = df["Transaction Amount"].apply(amount.format_amount)
        st.header(f"Top Transaction  Districts in {year} ")
        st.dataframe(df)

    def t_district(self):
        query=  f"""
        select District_Name, sum(District_amount) as total_amount
        from top_transaction_district_data
        group by District_Name
        order by total_amount desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['District', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 district transaction data")
        st.dataframe(df)
    def pincode(self,state,pincode, year, quater):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, Pincode, sum(Pincode_Transaction_amount) as total_amount
        from top_transaction_pincode_data
        where state='{state}' and Pincode='{pincode}' and year={year} and quater={quater}
        group by state, pincode
        order by total_amount desc;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} transaction data")
        st.dataframe(df)
    def s_pincode(self, state, year, quater):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        select state, Pincode, sum(Pincode_Transaction_amount) as total_amount
        from top_transaction_pincode_data
        where state='{state}' and year={year} and quater={quater}
        group by state, Pincode
        order by total_amount desc limit 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 pincode transaction data in {state} for {year} - {quater}")
        st.dataframe(df)
    def b_pincode(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query=  f"""
        select state, Pincode, sum(Pincode_Transaction_amount) as total_amount
        from top_transaction_pincode_data
        where state='{state}' and year={year}
        group by state, Pincode
        order by total_amount desc;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} transaction data for {year}")
        st.dataframe(df)

    def t_pincode(self):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, Pincode, sum(Pincode_Transaction_amount) as total_amount
        from top_transaction_pincode_data
        group by state, Pincode
        order by total_amount desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 pincode data")
        st.dataframe(df)
class User:
    def state(self,state,year, quater):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
                SELECT 
            state, 
            SUM(registeredUsers) AS total_users
        FROM (
            SELECT DISTINCT 
                year, 
                quater, 
                registeredUsers, 
                state
            FROM agg_user_data
            WHERE state = %s and year =%s AND quater = %s
        ) AS unique_users
        GROUP BY state;"""


        cursor_mysql.execute(query, (state, year, quater))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{state} user data for {year} - {quater}")
        st.dataframe(df)
    def quarter(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        SELECT 
            state,                  
            SUM(registeredUsers) AS total_users
        FROM (
            SELECT DISTINCT 
                year, 
                quater,
                registeredUsers,
                state
            FROM agg_user_data
            WHERE state = %s AND year = %s
        ) AS unique_users
        GROUP BY state;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{state} user data for {year} ")
        st.dataframe(df)

    def t_state(self):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        SELECT 
            state, 
            SUM(registeredUsers) AS total_users
        FROM (
            SELECT DISTINCT 
                year, 
                quater, 
                registeredUsers, 
                state
            FROM agg_user_data
            
        ) AS unique_users
        GROUP BY state
        order by total_users desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"Total 10 users in India by states")
        st.dataframe(df)
    def b_state(self,state):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, brand, sum(registeredUsers) as total_users
        from agg_user_data
        where state=%s
        group by state, brand
        order by total_users desc;"""


        cursor_mysql.execute(query, (state,))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'Brand', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"Total mobile brand users")
        st.dataframe(df)

    def district(self,district, state, year, quater):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, District_Name, sum(District_registeredUsers) as total_user
        from top_user_district_data
        where state=%s and District_Name=%s and year=%s and quater=%s
        group by District_Name
        order by total_user;"""


        cursor_mysql.execute(query, (state, district, year, quater))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state','District', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{district} total users")
        st.dataframe(df)
    def q_district(self, state, year, quater):
        cursor_mysql.execute("USE records;")
        query = f"""
        select state, District_Name, sum(District_registeredUsers) as total_users
        from top_user_district_data
        where state=%s and year=%s and quater=%s
        group by state, District_Name
        order by total_users desc;"""
        cursor_mysql.execute(query, (state, year, quater))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'District', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{state} transaction data for {year} - {quater}")
        st.dataframe(df)
    def b_district(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query=  f"""
        select state, District_Name, sum(District_registeredUsers) as total_users
        from top_user_district_data
        where state=%s and year=%s
        group by state, District_Name
        order by total_users desc;"""
        cursor_mysql.execute(query, (state,year))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'District', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{state} transaction data for {year}")
        st.dataframe(df)
    def t_district(self):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select District_Name, sum(District_registeredUsers) as total_users
        from top_user_district_data
        group by District_Name
        order by total_users desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['District', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"Total 10 users by District")
        st.dataframe(df)
    
    def pincode(self,state, pincode, year, quater):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, Pincode, sum(Pincode_registeredUsers) as total_users
        from top_user_pincode_data
        where state=%s and Pincode=%s and year=%s and quater=%s
        group by state, Pincode
        order by total_users desc;"""


        cursor_mysql.execute(query, (state, pincode, year, quater))
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'pincode', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"{state} transaction data")
        st.dataframe(df)
    def s_pincode(self, state):
        cursor_mysql.execute("USE records;")
        query = f"""
        select state, Pincode, sum(Pincode_registeredUsers) as total_users
        from top_user_pincode_data
        where state=%s
        group by state, Pincode
        order by total_users desc limit 10;"""
        cursor_mysql.execute(query, (state,))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'pincode', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"Top 10 pincode user data in {state}")
        st.dataframe(df)
    def q_pincode(self, state, year, quater):
        cursor_mysql.execute("USE records;")
        query = f"""
        select state, Pincode, sum(Pincode_registeredUsers) as total_users
        from top_user_pincode_data
        where state=%s and year=%s and quater=%s
        group by state, Pincode
        order by total_users desc;"""
        cursor_mysql.execute(query, (state, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'pincode', 'Total users'])
        df['users'] = df['Total users'].apply(amount.format_amount)
        st.header(f"Top pincode user data in {state} for {year} - {quater}")
        st.dataframe(df)

    def t_pincode(self):
        cursor_mysql.execute("USE records;")  # Select database

        query=  f"""
        select state, Pincode, sum(Pincode_registeredUsers) as total_users
        from top_user_pincode_data
        group by state, Pincode
        order by total_users desc limit 10;"""


        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df=pd.DataFrame(results, columns= ['state', 'pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 pincode data")
        st.dataframe(df)
class Insurance:
    def state(self, state, year, quater):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT 
            state,
            SUM(transaction_amount) AS total_amount
        FROM agg_insurance_data
        WHERE state = %s AND year = %s AND quater = %s
        GROUP BY state;"""
        cursor_mysql.execute(query, (state, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year} - {quater}")
        st.dataframe(df)
    def quarter(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            SUM(transaction_amount) AS total_amount
        FROM agg_insurance_data
        WHERE state = %s AND year = %s
        GROUP BY state;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year}")
        st.dataframe(df)
    def b_state(self, state):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
             state,
             sum(transaction_amount) AS total_amount
        FROM agg_insurance_data
        WHERE state = %s
        GROUP BY state
        ORDER BY total_amount DESC;

             """
        cursor_mysql.execute(query, (state,))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Total insurance data by brand in {state}")
        st.dataframe(df)


    def t_state(self):
        cursor_mysql.execute("USE records;")  # Select database
        query = """
        SELECT 
            state,

            SUM(transaction_amount) AS total_amount
        FROM agg_insurance_data
        GROUP BY state      
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 state insurance data")
        st.dataframe(df)
    def district(self, state, district, year, quater):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            District_Name,
            SUM(district_amount) AS total_amount
        FROM top_insurance_district_data
        WHERE state = %s AND District_Name = %s AND year = %s AND quater = %s
        GROUP BY state, District_Name
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query, (state, district, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'District', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{district} insurance data for {year} - {quater}")
        st.dataframe(df)
    def q_district(self, state, year, quater):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            District_Name,
            SUM(district_amount) AS total_amount
        FROM top_insurance_district_data
        WHERE state = %s AND year = %s AND quater = %s
        GROUP BY state, District_Name
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query, (state, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'District', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year} - {quater}")
        st.dataframe(df)
    def b_district(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            District_Name,
            SUM(district_amount) AS total_amount
        FROM top_insurance_district_data
        WHERE state = %s AND year = %s
        GROUP BY state, District_Name
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'District', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year}")
        st.dataframe(df)

    def t_district(self):
        cursor_mysql.execute("USE records;")  # Select database
        query = """
        SELECT 
            District_Name,
            SUM(district_amount) AS total_amount
        FROM top_insurance_district_data
        GROUP BY District_Name   
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['District', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 district insurance data")
        st.dataframe(df)
    def pincode(self, state, pincode, year, quater):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            Pincode,    
            SUM(Pincode_Transaction_amount) AS total_amount
        FROM top_insurance_pincode_data
        WHERE state = %s AND Pincode = %s AND year = %s AND quater = %s
        GROUP BY state, Pincode
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query, (state, pincode, year, quater))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year} - {quater}")
        st.dataframe(df)
    def b_pincode(self, state, pincode, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            Pincode,
            SUM(Pincode_Transaction_amount) AS total_amount
        FROM top_insurance_pincode_data
        WHERE state = %s AND Pincode = %s AND year = %s
        GROUP BY state, Pincode
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query, (state, pincode, year))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"{state} insurance data for {year}")
        st.dataframe(df)
    def s_pincode(self, state):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            state,
            Pincode,
            SUM(Pincode_Transaction_amount) AS total_amount
        FROM top_insurance_pincode_data
        WHERE state = %s
        GROUP BY state, Pincode
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query, (state,))
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 pincode insurance data in {state}")
        st.dataframe(df)
    def t_pincode(self):
        cursor_mysql.execute("USE records;")  # Select database
        query = """
        SELECT
            state,
            Pincode,
            SUM(Pincode_Transaction_amount) AS total_amount
        FROM top_insurance_pincode_data
        GROUP BY state, Pincode
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Pincode', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header(f"Top 10 pincode insurance data")
        st.dataframe(df)

class Date:
    def q(self):
        return {
            "1": "Jan - Mar",
            "2": "Apr - Jun",
            "3": "Jul - Sep",
            "4": "Oct - Dec"
        }
class Transaction_plot:
    def state(self, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT DISTINCT state, sum(transaction_amount) as total_amount
        FROM agg_transaction_data
        WHERE  year = %s
        group by state
        order by total_amount desc limit 10;"""
        cursor_mysql.execute(query, (year,))
        results = cursor_mysql.fetchall()
        if results:
            state_name = [row[0] for row in results]
            total_amount = [float(row[1]) for row in results]
            st.header(f"Transaction Data for {year}")
            st.write(f"Total States: {len(state_name)}")
            fig, ax = plt.subplots(figsize=(15, 6))
            ax.bar(state_name, total_amount, width=0.4)
            ax.set_ylabel('Total Amount (₹)')
            ax.set_title(f'Transaction Amount in  ({year})')
            ax.bar_label(ax.containers[0])
            ax.set_ylim(0, max(total_amount) * 1.2)
            st.pyplot(fig)
        else:
            st.warning("No data available for the selected state, year, and quarter.")
    def district_plot(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            District_Name,
            SUM(District_amount) AS total_amount
        FROM top_transaction_district_data
        WHERE state = %s AND year = %s
        GROUP BY District_Name
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        if results:
            district_name = [row[0] for row in results]
            total_amount = [float(row[1]) for row in results]
            st.header(f"Transaction Data for {state} in {year}")
            st.write(f"Total Districts: {len(district_name)}")
            fig, ax = plt.subplots(figsize=(15, 6))
            ax.bar(district_name, total_amount, width=0.4)
            ax.set_ylabel('Total Amount (₹)')
            ax.set_title(f'Transaction Amount in {state} ({year})')
            ax.bar_label(ax.containers[0])
            ax.set_ylim(0, max(total_amount) * 1.2)
            st.pyplot(fig)
        else:
            st.warning("No data available for the selected state, year, and quarter.")
class User_plot:
    def state(self, year):
        cursor_mysql.execute("USE records;")
        query = f"""
        SELECT DISTINCT state, sum(registeredUsers) as total_users
        FROM agg_user_data
        WHERE  year = %s
        group by state
        order by total_users desc limit 10;"""
        cursor_mysql.execute(query, (year,))
        results = cursor_mysql.fetchall()
        if results:
            state_name = [row[0] for row in results]
            total_users = [float(row[1]) for row in results]
            st.header(f"User Data for {year}")
            st.write(f"Total States: {len(state_name)}")
            fig, ax = plt.subplots(figsize=(15, 6))
            ax.bar(state_name, total_users, width=0.4)
            ax.set_ylabel('Total Users')
            ax.set_title(f'User Count in  ({year})')
            ax.bar_label(ax.containers[0])
            ax.set_ylim(0, max(total_users) * 1.2)
            st.pyplot(fig)
        else:
            st.warning("No data available for the selected state, year, and quarter.")
    def district_plot(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            District_Name,
            SUM(District_registeredUsers) AS total_users
        FROM top_user_district_data
        WHERE state = %s AND year = %s
        GROUP BY District_Name
        ORDER BY total_users DESC
        LIMIT 10;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        if results:
            district_name = [row[0] for row in results]
            total_users = [float(row[1]) for row in results]
            st.header(f"User Data for {state} in {year}")
            st.write(f"Total Districts: {len(district_name)}")
            fig, ax = plt.subplots(figsize=(15, 6))
            ax.bar(district_name, total_users, width=0.4)
            ax.set_ylabel('Total Users')
            ax.set_title(f'User Count in {state} ({year})')
            ax.bar_label(ax.containers[0])
            ax.set_ylim(0, max(total_users) * 1.2)
            st.pyplot(fig)



class Insurance_plot:
    def state(self, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT DISTINCT state, sum(transaction_amount) as total_amount
        FROM agg_insurance_data 
        WHERE  year = %s 
        group by state
        order by total_amount desc limit 10;"""
        cursor_mysql.execute(query, (year,))
        results = cursor_mysql.fetchall()
        if results:
            state_name = [row[0] for row in results]
            total_amount =[float(row[1]) for row in results]

            st.header(f"Insurance Data for {year}")
            st.write(f"Total States: {len(state_name)}")

            fig, ax = plt.subplots(figsize=(15, 6))  
            ax.bar(state_name, total_amount, width=0.4)  
            ax.set_ylabel('Total Amount (₹)')
            ax.set_title(f'Insurance Amount in  ({year})')
            ax.bar_label(ax.containers[0])  
            ax.set_ylim(0, max(total_amount) * 1.2)  

            st.pyplot(fig)

         

        else:
            st.warning("No data available for the selected state, year, and quarter.")
    def district_plot(self, state, year):
        cursor_mysql.execute("USE records;")  # Select database
        query = f"""
        SELECT
            District_Name,
            SUM(district_amount) AS total_amount
        FROM top_insurance_district_data
        WHERE state = %s AND year = %s
        GROUP BY District_Name
        ORDER BY total_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query, (state, year))
        results = cursor_mysql.fetchall()
        if results:
            district_name = [row[0] for row in results]
            total_amount = [float(row[1]) for row in results]
            st.header(f"Insurance Data for {state} in {year}")
            st.write(f"Total Districts: {len(district_name)}")
            fig, ax = plt.subplots(figsize=(15, 6))
            ax.bar(district_name, total_amount, width=0.4)
            ax.set_ylabel('Total Amount (₹)')
            ax.set_title(f'Insurance Amount in {state} ({year})')
            ax.bar_label(ax.containers[0])
            ax.set_ylim(0, max(total_amount) * 1.2)
            st.pyplot(fig)
        else:
            st.warning("No data available for the selected state, year, and quarter.")        
        
class question:
    def ques1(self):
        cursor_mysql.execute("USE records;")  # Select database
        query = """
        SELECT 
            state,  
            SUM(transaction_amount) AS total_amount
        FROM agg_transaction_data
        GROUP BY state
        ORDER BY total_amount asc
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total amount'])
        df['Amount'] = df['Total amount'].apply(amount.format_amount)
        st.header("Top 10 states by transaction amount")
        st.dataframe(df) 
        st.markdown("This table shows the top 10 states in India with the lowest transaction amounts. It provides insights into regions with potentially lower economic activity or adoption of digital payment methods.")
        fig, ax = plt.subplots(figsize=(15, 6))
        ax.bar(df['state'], df['Total amount'], width=0.4)
        ax.set_ylabel('Total Amount (₹)')
        ax.set_title('Top 10 States by Transaction Amount')
       
        st.pyplot(fig)     
    def ques2(self):
        cursor_mysql.execute("USE records;")
        query= """SELECT state, AVG(transaction_amount) AS avg_amount, AVG(transaction_count) AS avg_count
        FROM agg_transaction_data
        GROUP BY state
        ORDER BY avg_amount ASC, avg_count ASC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Average Amount', 'Average Count'])
        
        st.header("Top 10 states by average transaction amount and count")
        st.dataframe(df)
        st.markdown("This table shows the top 10 states in India with the lowest average transaction amounts and counts. It provides insights into regions with potentially lower economic activity or adoption of digital payment methods.")
        fig, ax = plt.subplots(figsize=(20, 6))
        ax.bar(df['state'], df['Average Amount'], width=0.4, label='Average Amount')
        ax.set_ylabel('Average Amount (₹)')
        ax.set_title('Top 10 States by Average Transaction Amount and Count')
        
        ax.legend()
        st.pyplot(fig)
    def ques3(self):
        cursor_mysql.execute("USE records;")
        query = """
        select transaction_type, sum(transaction_amount)/sum(transaction_count) as avg_amount
        from agg_transaction_data
        group by transaction_type
        order by avg_amount desc;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['Transaction Type', 'Average Amount'])
        #df['Average Amount'] = df['Average Amount'].apply(amount.format_amount)
        st.header("Average transaction amount by type")
        st.dataframe(df)
        fig, ax = plt.subplots(figsize=(15, 6))
        ax.bar(df['Transaction Type'], df['Average Amount'], width=0.4)
        ax.set_ylabel('Average Amount (₹)')
        ax.set_title('Average Transaction Amount by Type')
        
        
        st.pyplot(fig)
    def ques4(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT state, SUM(transaction_amount) AS total_insurance_amount
        FROM agg_insurance_data
        GROUP BY state
        ORDER BY total_insurance_amount DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total Insurance Amount'])
        
        st.header("Top 10 states by total insurance amount")
        st.dataframe(df)
        st.markdown("This table shows the top 10 states in India with the highest total insurance amounts. It provides insights into regions with potentially higher insurance penetration or economic activity.")
        fig, ax = plt.subplots(figsize=(15, 6))
        ax.bar(df['state'], df['Total Insurance Amount'], width=0.4)
        ax.set_ylabel('Total Insurance Amount (₹)')
        ax.set_title('Top 10 States by Total Insurance Amount')
           
        st.pyplot(fig)
    def ques5(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT year, quater, SUM(transaction_amount) AS total_insurance
        FROM agg_insurance_data
        GROUP BY year, quater
        ORDER BY year, quater;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['Year', 'Quarter', 'Total Insurance Amount'])
        #df['Total Insurance Amount'] = df['Total Insurance Amount'].apply(amount.format_amount)
        st.header("Total insurance amount by year and quarter")
        st.dataframe(df)
        st.markdown("This table shows the total insurance amounts in India by year and quarter. It provides insights into the growth and trends in the insurance sector over time.")
        fig, ax = plt.subplots(figsize=(22, 8))
        ax.bar(df['Year'].astype(str) + ' - ' + df['Quarter'].astype(str), df['Total Insurance Amount'], width=0.4)
        ax.set_ylabel('Total Insurance Amount (₹)')
        ax.set_title('Total Insurance Amount by Year and Quarter')
        ax.set_xlabel('year and quater')
        
        st.pyplot(fig)
    def ques6(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT year, quater, SUM(transaction_amount) AS total_amount
        FROM agg_transaction_data
        GROUP BY year, quater
        ORDER BY total_amount DESC;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['Year','quater', 'Total Amount'])
        #df['Average Amount'] = df['Average Amount'].apply(amount.format_amount)
        df['Year-quater'] = df['Year'].astype(str) + "-Q" + df['quater'].astype(str)
        st.header("Transaction data by quater")
        st.dataframe(df)
        fig, ax = plt.subplots(figsize=(27, 8))
        ax.bar(df['Year-quater'], df['Total Amount'], width=0.4, color='skyblue')

        ax.set_ylabel('Total Amount (₹)')
        ax.set_title('Transaction data by quater')
        
        st.pyplot(fig)
    def ques7(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT state, SUM(transaction_count) AS total_transactions
        FROM agg_transaction_data
        GROUP BY state
        ORDER BY total_transactions DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total Transaction'])
        #df['Total Transaction'] = df['Total Transaction'].apply(amount.format_amount)
        st.header("Total transaction volume")
        st.dataframe(df)
        fig, ax = plt.subplots(figsize=(15, 8))
        bar_labels = df['Total Transaction']
        
        ax.bar(df['state'], bar_labels, label=bar_labels)

        ax.set_xlabel('Total Transaction Volume')

        ax.set_ylabel('state')
        ax.set_title('Total Transaction Volume by states')
        st.pyplot(fig)
    def ques7(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT state, SUM(registeredUsers) AS total_users
        FROM map_user_data
        GROUP BY state
        ORDER BY total_users DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total users'])
        #df['Total Transaction'] = df['Total Transaction'].apply(amount.format_amount)
        st.header("Total users volume")
        st.dataframe(df)
        fig, ax = plt.subplots(figsize=(15, 8))
        bar_labels = df['Total users']       
        ax.bar(df['state'], bar_labels, label=bar_labels)
        ax.set_xlabel('Total users')
        ax.set_ylabel('state')
        ax.set_title('Total users by states')
        st.pyplot(fig)
    def ques8(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT state,
        SUM(registeredUsers) AS total_users,
        SUM(appOpens) AS total_opens,
        ROUND(SUM(appOpens) / NULLIF(SUM(registeredUsers), 0), 2) AS opens_per_user
            FROM map_user_data
        GROUP BY state
        HAVING total_users > 1000000  
        ORDER BY opens_per_user ASC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total users','Total app opens','open per user'])
        st.header("Total users volume")
        st.dataframe(df)
    def ques9(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT Pincode, SUM(Pincode_Transaction_amount) AS total_transaction_value
        FROM top_transaction_pincode_data
        GROUP BY Pincode
        ORDER BY total_transaction_value DESC
        LIMIT 10;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['Pincode', 'Total Transaction'])
        #df['Total Transaction'] = df['Total Transaction'].apply(amount.format_amount)
        st.header("Total transaction by Pincode")
        st.dataframe(df)
        fig, ax = plt.subplots(figsize=(15, 8))
        bar_labels = df['Total Transaction']
        
        ax.bar(df['Pincode'].astype(str), bar_labels, label=bar_labels)

        ax.set_xlabel('Total Transaction by Pincode')

        ax.set_ylabel('Pincode')
        ax.set_title('Total Transaction Volume by Pincode')
        st.pyplot(fig)
    def ques10(self):
        cursor_mysql.execute("USE records;")
        query = """
        SELECT state, year, quater, SUM(registeredUsers) AS total_users
        FROM agg_user_data
        GROUP BY state, year, quater
        ORDER BY state, year, quater;"""
        cursor_mysql.execute(query)
        results = cursor_mysql.fetchall()
        df = pd.DataFrame(results, columns=['state', 'Total users','quater','total_users'])
        df['growth_rate'] = df.groupby('state')['total_users'].pct_change()*100
        st.header("Total users volume")
        st.dataframe(df)

        

        



        
      

tab1, tab2, tab3 = st.tabs(["📕 Data", "📉 Insights","questions"])
with tab1:
    main=st.selectbox("Select", ["🔲 Payments", "🛡️ Insurance"])
    col1, col2, col3 =st.columns(3)
    with col2:
        st.image(r"D:\phonepe\phonepayimage.png")


    if main=='🔲 Payments':
        col1, col2 = st.columns(2)
        with col1:
            sidebar= st.sidebar.radio('Navigation',['Transaction','user'])
            if sidebar=="Transaction":
                inside=st.radio("Navigation",['State','District','Pincode'],horizontal=True)

                


                
                if inside=="State":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_transaction_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_transaction')
                    if selected_state:
                        cursor_mysql.execute(f"SELECT DISTINCT year FROM agg_transaction_data WHERE state='{selected_state}';")
                        year_result = cursor_mysql.fetchall()
                        years = [row[0] for row in year_result]
                        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_transaction')
                        if selected_year:
                            date= date()               
                            quarters = date.q()

                            selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select')
                            selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                            if selected_quarter:
                                with col2:
                                    transaction = Transaction()
                                    transaction.state(selected_state, selected_year, selected_quarter)
                                    
                                    transaction.t_state()
                                with col1:
                                    map_state = map.state_name_map
                                    cursor_mysql.execute("USE records;")
                                    cursor_mysql.execute(f"SELECT state, SUM(Transacion_amount) AS total_amount FROM map_transaction_data where year={selected_year} and quater={selected_quarter} GROUP BY state;")
                                    results = cursor_mysql.fetchall()
                                    df = pd.DataFrame(results, columns=['state', 'Total amount'])
                                    df['Amount'] = df['Total amount'].apply(amount.format_amount)
                                    df['state'] = df['state'].map(map_state)
                                    


                                    geojson_url = "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"
                                    geojson_data = requests.get(geojson_url).json() 
                                    
                                    fig = px.choropleth(
                                        df,
                                        geojson=geojson_data,
                                        
                                        featureidkey='properties.ST_NM',
                                        locations='state',
                                        color='Total amount',
                                        #color_continuous_scale=px.colors.sequential.Plasma,
                                        color_continuous_scale='Reds',
                                        labels={'Total amount': 'Total Transaction Amount'},
                                        title=f"Total Transaction Amount by State in {selected_year} - {selected_quarter_label}",
                                        scope='asia',
                                        template='plotly_white'
                                    )
                                    fig.update_geos(fitbounds="locations", visible=False)
                                    st.plotly_chart(fig, use_container_width=True)




                    

                elif inside=="District":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_transaction_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_transaction_district')
                    if selected_state:
                        cursor_mysql.execute(f"SELECT DISTINCT District_name FROM top_transaction_district_data WHERE state='{selected_state}';")
                        district_result = cursor_mysql.fetchall()
                        districts = [row[0] for row in district_result]
                        selected_district = st.selectbox("Select District", districts, index=0, key='district_select_transaction')
                        if selected_district:
                            cursor_mysql.execute(f"SELECT DISTINCT year FROM top_transaction_district_data WHERE state='{selected_state}' AND District_name='{selected_district}';")
                            year_result = cursor_mysql.fetchall()
                            years = [row[0] for row in year_result]
                            selected_year = st.selectbox("Select Year", years, index=0, key='year_select_transaction_district')
                            if selected_year:
                                date = date()
                                quarters = date.q()
                                selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_transaction_district')
                                selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                                if selected_quarter:
                                    with col2:
                                        transaction = Transaction()
                                        transaction.district(selected_state, selected_district, selected_year, selected_quarter)
                                        transaction.b_district(selected_year)
                                        transaction.t_district()

                    

                elif inside=="Pincode":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_transaction_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_transaction_pincode')
                    if selected_state:
                        cursor_mysql.execute(f"SELECT DISTINCT Pincode FROM top_transaction_pincode_data WHERE state='{selected_state}';")
                        pincode_result = cursor_mysql.fetchall()
                        pincodes = [row[0] for row in pincode_result]
                        selected_pincode = st.selectbox("Select Pincode", pincodes, index=0, key='pincode_select_transaction')
                        if selected_pincode:
                            cursor_mysql.execute(f"SELECT DISTINCT year FROM top_transaction_pincode_data WHERE state='{selected_state}' AND Pincode='{selected_pincode}';")
                            year_result = cursor_mysql.fetchall()
                            years = [row[0] for row in year_result]
                            selected_year = st.selectbox("Select Year", years, index=0, key='year_select_transaction_pincode')
                            if selected_year:
                                date = date()
                                quarters = date.q()
                                selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_transaction_pincode')
                                selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                                if selected_quarter:
                                    with col2:
                                        transaction = Transaction()
                                        transaction.pincode(selected_state, selected_pincode, selected_year, selected_quarter)
                                        transaction.s_pincode(selected_state, selected_year, selected_quarter)
                                        transaction.b_pincode(selected_state, selected_year)
                                        transaction.t_pincode()

            elif sidebar=="user":
                inside=st.radio("Navigation",['State','District','Pincode'],horizontal=True)
                if inside=="State":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_user_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_user')
                    if selected_state:
                        cursor_mysql.execute(f"SELECT DISTINCT year FROM agg_user_data WHERE state='{selected_state}';")
                        year_result = cursor_mysql.fetchall()
                        years = [row[0] for row in year_result]
                        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_user')
                        if selected_year:
                            date = date()               
                            quarters = date.q()
                            selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_user')
                            selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]   
                            if selected_quarter:
                                with col2:
                                    user = User()
                                    user.state(selected_state, selected_year, selected_quarter)
                                    
                                    user.quarter(selected_state, selected_year)
                                    user.t_state()
                                    user.b_state(selected_state) 
                                with col1:
                                    map_state = map.state_name_map
                                    cursor_mysql.execute("USE records;")
                                    cursor_mysql.execute(f"SELECT state, SUM(registeredUsers) AS total_users FROM agg_user_data where year={selected_year} and quater={selected_quarter} GROUP BY state;")
                                    results = cursor_mysql.fetchall()
                                    df = pd.DataFrame(results, columns=['state', 'Total users'])
                                    df['users'] = df['Total users'].apply(amount.format_amount)
                                    df['state'] = df['state'].map(map_state)
                                    geojson_url = "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"
                                    geojson_data = requests.get(geojson_url).json()
                                    fig = px.choropleth(
                                        df,
                                        geojson=geojson_data,
                                        featureidkey='properties.ST_NM',
                                        locations='state',
                                        color='Total users',
                                        color_continuous_scale=px.colors.sequential.Plasma,
                                        labels={'Total users': 'Total Registered Users'},
                                        title=f"Total Registered Users by State in {selected_year} - {selected_quarter_label}",
                                        scope='asia',
                                        template='plotly_white'
                                    )
                                    fig.update_geos(fitbounds="locations", visible=False)
                                    st.plotly_chart(fig, use_container_width=True)   
                elif inside=="District":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_user_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_user_district')
                    if selected_state:
                        cursor_mysql.execute(f"SELECT DISTINCT District_Name FROM top_user_district_data WHERE state='{selected_state}';")
                        district_result = cursor_mysql.fetchall()
                        districts = [row[0] for row in district_result]
                        selected_district = st.selectbox("Select District", districts, index=0, key='district_select_user')
                        if selected_district:
                            cursor_mysql.execute(f"SELECT DISTINCT year FROM top_user_district_data WHERE state='{selected_state}' AND District_Name='{selected_district}';")
                            year_result = cursor_mysql.fetchall()
                            years = [row[0] for row in year_result]
                            selected_year = st.selectbox("Select Year", years, index=0, key='year_select_user_district')
                            if selected_year:   
                                date = date()
                                quarters = date.q()
                                selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_user_district')
                                selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                                if selected_quarter:
                                    with col2:
                                        user = User()
                                        user.district(selected_district, selected_state, selected_year, selected_quarter)
                                        
                                        user.q_district(selected_state, selected_year, selected_quarter)
                                        user.b_district(selected_state, selected_year)
                                        user.t_district()
                elif inside=="Pincode":
                    cursor_mysql.execute("use records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_user_data;")
                    state_result = cursor_mysql.fetchall()
                    state = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", state, index=0, key='state_select_user_pincode')
                    if selected_state:  
                        cursor_mysql.execute(f"SELECT DISTINCT Pincode FROM top_user_pincode_data WHERE state='{selected_state}';")
                        pincode_result = cursor_mysql.fetchall()
                        pincodes = [row[0] for row in pincode_result]
                        selected_pincode = st.selectbox("Select Pincode", pincodes, index=0, key='pincode_select_user')
                        if selected_pincode:
                            cursor_mysql.execute(f"SELECT DISTINCT year FROM top_user_pincode_data WHERE state='{selected_state}' AND Pincode='{selected_pincode}';")
                            year_result = cursor_mysql.fetchall()
                            years = [row[0] for row in year_result]
                            selected_year = st.selectbox("Select Year", years, index=0, key='year_select_user_pincode')
                            if selected_year:
                                date = date()
                                quarters = date.q()
                                selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_user_pincode')
                                selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                                if selected_quarter:
                                    with col2:
                                        user = User()
                                        user.pincode(selected_state, selected_pincode, selected_year, selected_quarter)
                                        user.q_pincode(selected_state, selected_year, selected_quarter)
                                        user.s_pincode(selected_state)
                                        user.t_pincode()
                                        st.write("Pincode user data is available only for 2023 and 2024.")
            else:
                st.header("Please select a valid option from the sidebar.")
        
    elif main=='🛡️ Insurance':
        col1, col2 = st.columns(2)
        with col1:
            sidebar = st.radio('Navigation', ['State', 'District', 'Pincode'], horizontal=True)
            if sidebar == "State":
                cursor_mysql.execute("use records;")
                cursor_mysql.execute("SELECT DISTINCT state FROM agg_insurance_data;")
                state_result = cursor_mysql.fetchall()
                state = [row[0] for row in state_result]
                selected_state = st.selectbox("Select State", state, index=0, key='state_select_insurance')
                if selected_state:
                    cursor_mysql.execute(f"SELECT DISTINCT year FROM agg_insurance_data WHERE state='{selected_state}';")
                    year_result = cursor_mysql.fetchall()
                    years = [row[0] for row in year_result]
                    selected_year = st.selectbox("Select Year", years, index=0, key='year_select_insurance')
                    if selected_year:
                        date = date()
                        quarters = date.q()
                        selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_insurance')
                        selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                        if selected_quarter:
                            with col2:
                                insurance = Insurance()
                                insurance.state(selected_state, selected_year, selected_quarter)
                                insurance.quarter(selected_state, selected_year)
                                insurance.b_state(selected_state)
                                insurance.t_state()
                            with col1:
                                map_state = map.state_name_map
                                cursor_mysql.execute("USE records;")
                                cursor_mysql.execute(f"SELECT state, SUM(transaction_amount) AS total_amount FROM agg_insurance_data where year={selected_year} and quater={selected_quarter} GROUP BY state;")
                                results = cursor_mysql.fetchall()
                                df = pd.DataFrame(results, columns=['state', 'Total amount'])
                                df['Amount'] = df['Total amount'].apply(amount.format_amount)
                                df['state'] = df['state'].map(map_state)
                                geojson_url = "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"
                                geojson_data = requests.get(geojson_url).json()
                                fig = px.choropleth(
                                    df,
                                    geojson=geojson_data,
                                    featureidkey='properties.ST_NM',
                                    locations='state',
                                    color='Total amount',
                                    color_continuous_scale=px.colors.sequential.Plasma,
                                    labels={'Total amount': 'Total Insurance Amount'},
                                    title=f"Total Insurance Amount by State in {selected_year} - {selected_quarter_label}",
                                    scope='asia',
                                    template='plotly_white'
                                )
                                fig.update_geos(fitbounds="locations", visible=False)
                                st.plotly_chart(fig, use_container_width=True)

                                
            elif sidebar == "District":
                cursor_mysql.execute("use records;")
                cursor_mysql.execute("SELECT DISTINCT state FROM agg_insurance_data;")
                state_result = cursor_mysql.fetchall()
                state = [row[0] for row in state_result]
                selected_state = st.selectbox("Select State", state, index=0, key='state_select_insurance_district')
                if selected_state:
                    cursor_mysql.execute(f"SELECT DISTINCT District_Name FROM top_insurance_district_data WHERE state='{selected_state}';")
                    district_result = cursor_mysql.fetchall()
                    districts = [row[0] for row in district_result]
                    selected_district = st.selectbox("Select District", districts, index=0, key='district_select_insurance')
                    if selected_district:
                        cursor_mysql.execute(f"SELECT DISTINCT year FROM top_insurance_district_data WHERE state='{selected_state}' AND District_Name='{selected_district}';")
                        year_result = cursor_mysql.fetchall()
                        years = [row[0] for row in year_result]
                        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_insurance_district')
                        if selected_year:
                            date = date()
                            quarters = date.q()
                            selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_insurance_district')
                            selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                            if selected_quarter:
                                with col2:
                                    insurance = Insurance()
                                    insurance.district(selected_state, selected_district, selected_year, selected_quarter)
                                    insurance.q_district(selected_state, selected_year, selected_quarter)
                                    insurance.b_district(selected_state, selected_year)
                                    insurance.t_district()
                                    
            elif sidebar == "Pincode":
                cursor_mysql.execute("use records;")
                cursor_mysql.execute("SELECT DISTINCT state FROM agg_insurance_data;")
                state_result = cursor_mysql.fetchall()
                state = [row[0] for row in state_result]
                selected_state = st.selectbox("Select State", state, index=0, key='state_select_insurance_pincode')
                if selected_state:
                    cursor_mysql.execute(f"SELECT DISTINCT pincode FROM top_insurance_pincode_data WHERE state='{selected_state}';")
                    pincode_result = cursor_mysql.fetchall()
                    pincodes = [row[0] for row in pincode_result]
                    selected_pincode = st.selectbox("Select Pincode", pincodes, index=0, key='pincode_select_insurance')
                    if selected_pincode:
                        cursor_mysql.execute(f"SELECT DISTINCT year FROM top_insurance_pincode_data WHERE state='{selected_state}' AND pincode='{selected_pincode}';")
                        year_result = cursor_mysql.fetchall()
                        years = [row[0] for row in year_result]
                        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_insurance_pincode')
                        if selected_year:
                            date = date()
                            quarters = date.q()
                            selected_quarter_label = st.selectbox("Select Quarter", options=list(quarters.values()), key='quarter_select_insurance_pincode')
                            selected_quarter = [k for k, v in quarters.items() if v == selected_quarter_label][0]
                            if selected_quarter:                           
                                with col2:  
                                    insurance = Insurance()
                                    insurance.pincode(selected_state, selected_pincode, selected_year, selected_quarter)                               
                                    insurance.b_pincode(selected_state, selected_pincode, selected_year)
                                    insurance.s_pincode(selected_state)
                                    insurance.t_pincode()


with tab2:
    re=st.radio("Select Report", ["📊 Transaction Data","👤 User Data", "🛡️ Insurance Data"], horizontal=True)
    if re=="📊 Transaction Data":
        st.subheader("Transaction Data")
        transaction_plot = Transaction_plot()
        cursor_mysql.execute("USE records;")
        cursor_mysql.execute("SELECT DISTINCT year FROM agg_transaction_data;")
        year_result = cursor_mysql.fetchall()
        years = [row[0] for row in year_result]
        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_transaction_plot')
        if selected_year:
            with st.spinner("Loading Transaction Data..."):
                transaction_plot.state(selected_year)
                st.success("Transaction data visualized successfully!")
                st.subheader("District-wise Transaction Data")
                cursor_mysql.execute("USE records;")
                cursor_mysql.execute("SELECT DISTINCT state FROM agg_transaction_data;")
                state_result = cursor_mysql.fetchall()
                states = [row[0] for row in state_result]
                selected_state = st.selectbox("Select State", states, index=0, key='state_select_transaction_plot')
                if selected_state:
                    transaction_plot.district_plot(selected_state, selected_year)
                    st.success("District-wise transaction data visualized successfully!")
                    


    elif re=="👤 User Data":
        st.subheader("User Data")
        user_plot = User_plot()
        cursor_mysql.execute("USE records;")
        cursor_mysql.execute("SELECT DISTINCT year FROM agg_user_data;")
        year_result = cursor_mysql.fetchall()
        years = [row[0] for row in year_result]
        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_user_plot')
        if selected_year:
            with st.spinner("Loading User Data..."):
                user_plot.state(selected_year)
                st.success("User data visualized successfully!")
                st.subheader("District-wise User Data")
                cursor_mysql.execute("USE records;")
                cursor_mysql.execute("SELECT DISTINCT state FROM agg_user_data;")
                state_result = cursor_mysql.fetchall()
                states = [row[0] for row in state_result]
                selected_state = st.selectbox("Select State", states, index=0, key='state_select_user_plot')
                if selected_state:
                    user_plot.district_plot(selected_state, selected_year)
                    st.success("District-wise user data visualized successfully!")
    elif re=="🛡️ Insurance Data":
        st.subheader("Insurance Data")
        insurance_plot = Insurance_plot()
        cursor_mysql.execute("USE records;")
        cursor_mysql.execute("SELECT DISTINCT year FROM agg_insurance_data;")
        year_result = cursor_mysql.fetchall()
        years = [row[0] for row in year_result]
        selected_year = st.selectbox("Select Year", years, index=0, key='year_select_insurance_plot')
        if selected_year:
            with st.spinner("Loading Insurance Data..."):
                    insurance_plot.state(selected_year)
                    st.success("Insurance data visualized successfully!")
                    st.subheader("District-wise Insurance Data")
                    cursor_mysql.execute("USE records;")
                    cursor_mysql.execute("SELECT DISTINCT state FROM agg_insurance_data;")
                    state_result = cursor_mysql.fetchall()
                    states = [row[0] for row in state_result]
                    selected_state = st.selectbox("Select State", states, index=0, key='state_select_insurance_plot')
                    if selected_state:
                        insurance_plot.district_plot(selected_state, selected_year)
                        st.success("District-wise insurance data visualized successfully!")




        


        

with tab3:
    col1, col2, col3 = st.columns(3)
    with col2:
        st.subheader("Questions")
    ques=st.selectbox("Select Question", ["states with lowest transaction amount",
                                          " Which states are underperforming (lowest transaction amount and count) consistently?",
                                          "Average payment types per counts",
                                          "Which states have the highest total insurance transaction amount?",
                                          "Insurance transaction trends by year and quarter",
                                          "Which quarters had the highest transaction activity",
                                          "Which states have the highest overall transaction volume?",
                                          "Which states have the highest number of registered users?",
                                          'Which states show the lowest user engagement despite high registrations?',
                                          "Which pin codes have the highest transaction value?",
                                          'What is the quarterly growth rate in user registrations for each state?'])





    if ques=="states with lowest transaction amount":
        question_instance = question()
        question_instance.ques1()
    elif ques==" Which states are underperforming (lowest transaction amount and count) consistently?":
        question_instance = question()
        question_instance.ques2()
    elif ques=="Average payment types per counts":
        question_instance = question()
        question_instance.ques3()
    elif ques=="Which states have the highest total insurance transaction amount?":
        question_instance = question()
        question_instance.ques4()
    elif ques=="Insurance transaction trends by year and quarter":
        question_instance = question()
        question_instance.ques5()
    elif ques=='Which quarters had the highest transaction activity':
        question_instance = question()
        question_instance.ques6()
    elif ques=='Which states have the highest overall transaction volume?':
        question_instance = question()
        question_instance.ques7()
    elif ques=="Which states have the highest number of registered users?":
        question_instance = question()
        question_instance.ques7()
    elif ques=='Which states show the lowest user engagement despite high registrations?':
        q = question()
        q.ques8()
    elif ques=="Which pin codes have the highest transaction value?":
        q = question()
        q.ques9()
    elif ques=='What is the quarterly growth rate in user registrations for each state?':
        q = question()
        q.ques10()
    

                    
    