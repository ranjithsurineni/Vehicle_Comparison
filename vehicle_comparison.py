import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# Set page configuration
st.set_page_config(
    page_title="Indian Vehicle Comparison & EMI Analysis",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Format Indian currency
def format_currency(amount):
    return f"₹{amount:,.0f}"

# Load vehicle data from external CSV file
@st.cache_data
def load_vehicle_data():
    # Check if the data file exists
    if not os.path.exists("indian_vehicles.csv"):
        st.error("Data file 'indian_vehicles.csv' not found. Please make sure it exists in the same directory as this application.")
        st.stop()
    
    try:
        df = pd.read_csv("indian_vehicles.csv")
        return df
    except Exception as e:
        st.error(f"Error loading data file: {e}")
        st.stop()

# EMI calculation function
def calculate_emi(principal, rate, tenure):
    rate_monthly = rate / 12 / 100
    emi = (principal * rate_monthly * (1 + rate_monthly)**tenure) / ((1 + rate_monthly)**tenure - 1)
    return emi

# Total interest payable
def total_interest_payable(emi, tenure, principal):
    return (emi * tenure) - principal

# App title and description
st.title("🏍️ Indian Vehicle Comparison & EMI Analysis Tool")
st.markdown("""
This tool helps you compare different vehicles available in the Indian market and analyze financing options to make an informed decision.
Compare specifications, calculate EMI, and find the best vehicle based on your financial preferences.
""")

# Load data from external file
df = load_vehicle_data()

# Sidebar for user inputs
st.sidebar.header("Financial Parameters")

# Financial inputs
down_payment_percent = st.sidebar.slider("Down Payment Percentage", 10, 50, 20)
interest_rate = st.sidebar.slider("Interest Rate (%)", 8.0, 18.0, 10.5)
tenure_years = st.sidebar.slider("Loan Tenure (Years)", 1, 5, 3)
tenure_months = tenure_years * 12

# Vehicle selection
st.sidebar.header("Vehicle Selection")
selected_vehicles = st.sidebar.multiselect(
    "Select vehicles to compare",
    options=df['Vehicle'].tolist(),
    default=df['Vehicle'].tolist()[:3]
)

# Filter data based on selection
filtered_df = df[df['Vehicle'].isin(selected_vehicles)].reset_index(drop=True)

# Main content area
if len(selected_vehicles) == 0:
    st.warning("Please select at least one vehicle from the sidebar.")
else:
    # Calculate financials for each vehicle
    financial_data = []
    for idx, row in filtered_df.iterrows():
        vehicle_price = row['Showroom_Price']
        down_payment = (down_payment_percent / 100) * vehicle_price
        loan_amount = vehicle_price - down_payment
        emi = calculate_emi(loan_amount, interest_rate, tenure_months)
        total_interest = total_interest_payable(emi, tenure_months, loan_amount)
        total_payment = loan_amount + total_interest
        
        financial_data.append({
            'Vehicle': row['Vehicle'],
            'Showroom_Price': vehicle_price,
            'Down_Payment': down_payment,
            'Loan_Amount': loan_amount,
            'EMI': emi,
            'Total_Interest': total_interest,
            'Total_Payment': total_payment
        })
    
    financial_df = pd.DataFrame(financial_data)
    
    # Display vehicle comparison
    st.header("Vehicle Comparison")
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["Specifications", "Financial Analysis", "Visual Comparison", "EMI Schedule"])
    
    with tab1:
        st.subheader("Technical Specifications")
        spec_cols = ['Vehicle', 'Type', 'Showroom_Price', 'Mileage_kmpl', 'Engine_CC', 
                    'Fuel_Capacity_L', 'Torque_Nm', 'Power_HP', 'Seating_Capacity', 
                    'Transmission', 'Fuel_Type', 'Color_Options']
        
        # Format the dataframe for display
        display_df = filtered_df[spec_cols].copy()
        display_df['Showroom_Price'] = display_df['Showroom_Price'].apply(format_currency)
        
        st.dataframe(display_df, use_container_width=True)
    
    with tab2:
        st.subheader("Financial Comparison")
        
        # Format financial dataframe for display
        display_financial_df = financial_df.copy()
        for col in ['Showroom_Price', 'Down_Payment', 'Loan_Amount', 'EMI', 'Total_Interest', 'Total_Payment']:
            display_financial_df[col] = display_financial_df[col].apply(format_currency)
        
        st.dataframe(display_financial_df, use_container_width=True)
        
        # Financial metrics comparison
        col1, col2, col3 = st.columns(3)
        
        with col1:
            min_emi_vehicle = financial_df.loc[financial_df['EMI'].idxmin()]['Vehicle']
            min_emi_value = financial_df['EMI'].min()
            st.metric("Lowest EMI", format_currency(min_emi_value), min_emi_vehicle)
        
        with col2:
            min_total_interest_vehicle = financial_df.loc[financial_df['Total_Interest'].idxmin()]['Vehicle']
            min_total_interest_value = financial_df['Total_Interest'].min()
            st.metric("Least Total Interest", format_currency(min_total_interest_value), min_total_interest_vehicle)
        
        with col3:
            min_down_payment_vehicle = financial_df.loc[financial_df['Down_Payment'].idxmin()]['Vehicle']
            min_down_payment_value = financial_df['Down_Payment'].min()
            st.metric("Lowest Down Payment", format_currency(min_down_payment_value), min_down_payment_vehicle)
    
    with tab3:
        st.subheader("Visual Comparison")
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=("Showroom Price (₹)", "EMI Amount (₹)", "Total Interest (₹)", "Power (HP) vs Torque (Nm)")
        )
        
        # Showroom Price
        fig.add_trace(
            go.Bar(x=financial_df['Vehicle'], y=financial_df['Showroom_Price'], name="Showroom Price"),
            row=1, col=1
        )
        
        # EMI Amount
        fig.add_trace(
            go.Bar(x=financial_df['Vehicle'], y=financial_df['EMI'], name="EMI Amount"),
            row=1, col=2
        )
        
        # Total Interest
        fig.add_trace(
            go.Bar(x=financial_df['Vehicle'], y=financial_df['Total_Interest'], name="Total Interest"),
            row=2, col=1
        )
        
        # Power vs Torque
        fig.add_trace(
            go.Scatter(x=filtered_df['Vehicle'], y=filtered_df['Power_HP'], 
                      mode='markers+lines', name="Power (HP)", marker=dict(size=10)),
            row=2, col=2
        )
        fig.add_trace(
            go.Scatter(x=filtered_df['Vehicle'], y=filtered_df['Torque_Nm'], 
                      mode='markers+lines', name="Torque (Nm)", marker=dict(size=10)),
            row=2, col=2
        )
        
        fig.update_layout(height=600, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)
        
        # Additional visualizations
        st.subheader("Mileage Comparison")
        fig_mileage = px.bar(filtered_df, x='Vehicle', y='Mileage_kmpl', 
                            title="Fuel Efficiency Comparison (kmpl)")
        st.plotly_chart(fig_mileage, use_container_width=True)
    
    with tab4:
        st.subheader("EMI Schedule for Selected Vehicle")
        
        selected_for_schedule = st.selectbox("Select vehicle for EMI schedule", financial_df['Vehicle'].tolist())
        
        if selected_for_schedule:
            vehicle_financial = financial_df[financial_df['Vehicle'] == selected_for_schedule].iloc[0]
            vehicle_price = vehicle_financial['Showroom_Price']
            down_payment = vehicle_financial['Down_Payment']
            loan_amount = vehicle_financial['Loan_Amount']
            emi = vehicle_financial['EMI']
            interest_rate_val = interest_rate
            
            # Generate EMI schedule
            schedule_data = []
            balance = loan_amount
            rate_monthly = interest_rate_val / 12 / 100
            
            for month in range(1, tenure_months + 1):
                interest_component = balance * rate_monthly
                principal_component = emi - interest_component
                balance -= principal_component
                
                schedule_data.append({
                    'Month': month,
                    'EMI': emi,
                    'Principal': principal_component,
                    'Interest': interest_component,
                    'Balance': balance if balance > 0 else 0
                })
            
            schedule_df = pd.DataFrame(schedule_data)
            
            # Display schedule
            formatted_schedule_df = schedule_df.copy()
            for col in ['EMI', 'Principal', 'Interest', 'Balance']:
                formatted_schedule_df[col] = formatted_schedule_df[col].apply(lambda x: f"₹{x:,.2f}")
            
            st.dataframe(formatted_schedule_df, use_container_width=True)
            
            # Pie chart for payment breakdown
            total_principal = loan_amount
            total_interest_val = vehicle_financial['Total_Interest']
            
            fig_pie = go.Figure(data=[go.Pie(
                labels=['Principal', 'Interest'],
                values=[total_principal, total_interest_val],
                hole=.4,
                textinfo='label+value',
                texttemplate='%{label}: ₹%{value:,.0f}'
            )])
            fig_pie.update_layout(title="Payment Breakdown: Principal vs Interest")
            st.plotly_chart(fig_pie, use_container_width=True)
            
            # Payment over time chart
            fig_payment = go.Figure()
            fig_payment.add_trace(go.Scatter(
                x=schedule_df['Month'], 
                y=schedule_df['Principal'].cumsum(),
                name='Principal Paid',
                stackgroup='one'
            ))
            fig_payment.add_trace(go.Scatter(
                x=schedule_df['Month'], 
                y=schedule_df['Interest'].cumsum(),
                name='Interest Paid',
                stackgroup='one'
            ))
            fig_payment.update_layout(
                title='Cumulative Payment Over Time',
                xaxis_title='Month',
                yaxis_title='Amount (₹)'
            )
            st.plotly_chart(fig_payment, use_container_width=True)

# Data management section
st.sidebar.header("Data Management")
if st.sidebar.checkbox("Show Raw Data"):
    st.subheader("Raw Vehicle Data")
    raw_display_df = df.copy()
    raw_display_df['Showroom_Price'] = raw_display_df['Showroom_Price'].apply(format_currency)
    st.dataframe(raw_display_df, use_container_width=True)

# File upload section for updating data
st.sidebar.header("Update Vehicle Data")
uploaded_file = st.sidebar.file_uploader("Upload new vehicle data (CSV)", type="csv")
if uploaded_file is not None:
    try:
        new_df = pd.read_csv(uploaded_file)
        # Validate the uploaded file has the required columns
        required_columns = ['Vehicle', 'Type', 'Showroom_Price', 'Mileage_kmpl', 'Engine_CC', 
                           'Fuel_Capacity_L', 'Torque_Nm', 'Power_HP', 'Seating_Capacity', 
                           'Transmission', 'Fuel_Type', 'Color_Options']
        
        if all(col in new_df.columns for col in required_columns):
            # Save the uploaded file
            new_df.to_csv("indian_vehicles.csv", index=False)
            st.sidebar.success("Data updated successfully! Please refresh the page to see changes.")
        else:
            st.sidebar.error("Uploaded file doesn't have all required columns.")
    except Exception as e:
        st.sidebar.error(f"Error processing uploaded file: {e}")

# Footer
st.markdown("---")
st.markdown("""
**Note**: This tool uses data from the external CSV file. 
For actual vehicle purchases, please verify specifications and financing details with authorized dealers.
Actual interest rates and offers may vary based on your credit profile and ongoing promotions.
""")

# Display file info
st.sidebar.info(f"Loaded {len(df)} vehicles from external data file.")