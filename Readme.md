# 🏍️ Indian Vehicle Comparison & EMI Analysis Tool

A comprehensive Streamlit application that helps users compare different vehicles available in the Indian market and analyze financing options to make informed purchasing decisions.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red)
![Pandas](https://img.shields.io/badge/Pandas-2.0.0-green)
![Plotly](https://img.shields.io/badge/Plotly-5.15.0-purple)

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Data Format](#-data-format)
- [Customization](#-customization)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)

## ✨ Features

- **Vehicle Comparison**: Compare multiple Indian vehicles based on technical specifications
- **EMI Calculation**: Calculate EMI based on down payment, interest rate, and tenure
- **Financial Analysis**: Compare total interest, down payment, and overall cost in Indian Rupees
- **Interactive Visualizations**: Charts and graphs for better comparison
- **EMI Schedule**: Detailed breakdown of monthly payments
- **External Data Support**: Load vehicle data from CSV files
- **Data Management**: Update vehicle data through file uploads

## 🎥 Demo

![Application Demo](demo.gif)

*Note: Add a actual screenshot or screen recording of your application here*

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/your-username/indian-vehicle-comparison.git
cd indian-vehicle-comparison
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

4. Create the data file:
   - Option 1: Use the sample data provided in `sample_indian_vehicles.csv`
   - Option 2: Create your own `indian_vehicles.csv` file following the data format below

## 📖 Usage

1. Start the application:
```bash
streamlit run vehicle_comparison_app.py
```

2. Open your web browser and navigate to the URL shown in the terminal (typically http://localhost:8501)

3. Adjust financial parameters in the sidebar:
   - Down Payment Percentage
   - Interest Rate
   - Loan Tenure

4. Select vehicles to compare from the dropdown menu

5. Explore different tabs:
   - **Specifications**: View technical details of selected vehicles
   - **Financial Analysis**: Compare financial metrics
   - **Visual Comparison**: Interactive charts and graphs
   - **EMI Schedule**: Detailed payment breakdown

6. To update vehicle data:
   - Use the "Update Vehicle Data" section in the sidebar
   - Upload a CSV file with the correct format

## 📁 Project Structure

```
indian-vehicle-comparison/
├── vehicle_comparison_app.py  # Main application file
├── indian_vehicles.csv        # Vehicle data (create this)
├── sample_indian_vehicles.csv # Sample data file
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── .gitignore               # Git ignore file
```

## 📊 Data Format

The application expects a CSV file with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Vehicle | Name of the vehicle | "Bajaj Pulsar 150" |
| Type | Vehicle category | "Sports Bike" |
| Showroom_Price | Price in Indian Rupees | 120000 |
| Mileage_kmpl | Fuel efficiency | 45 |
| Engine_CC | Engine displacement | 150 |
| Fuel_Capacity_L | Fuel tank capacity | 15 |
| Torque_Nm | Torque in Newton-meters | 13.4 |
| Power_HP | Power in Horsepower | 14 |
| Seating_Capacity | Number of seats | 2 |
| Transmission | Type of transmission | "5-speed" |
| Fuel_Type | Type of fuel | "Petrol" |
| Color_Options | Available colors | "Red, Black, Blue" |

## 🛠️ Customization

### Adding New Vehicle Fields

To add new fields to the vehicle data:

1. Update your CSV file with the new column
2. Modify the `load_vehicle_data()` function to include the new field
3. Update the display sections in the application to show the new data

### Modifying Financial Calculations

The EMI calculation logic is in the `calculate_emi()` function. You can modify this function to implement different financial models or account for additional factors like processing fees.

### Styling Changes

The application uses Streamlit's built-in styling. You can customize the appearance by:
- Modifying page configuration in `st.set_page_config()`
- Adding custom CSS with `st.markdown()` and HTML tags
- Changing color schemes in Plotly charts

## 🤝 Contributing

We welcome contributions to improve this tool! Here's how you can help:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Areas for Improvement

- Additional visualization types
- Integration with real-time vehicle data APIs
- Enhanced mobile responsiveness
- More advanced financial modeling
- Multi-language support

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgements

- [Streamlit](https://streamlit.io/) for the amazing web application framework
- [Plotly](https://plotly.com/) for interactive visualizations
- [Pandas](https://pandas.pydata.org/) for data manipulation
- Indian automotive websites for vehicle specification data

## 📞 Support

If you have any questions or encounter issues:

1. Check the [FAQ](#faq) section below
2. Search existing [GitHub Issues](https://github.com/your-username/indian-vehicle-comparison/issues)
3. Create a new issue with details about your problem

## ❓ FAQ

**Q: The application won't start. What should I do?**
A: Make sure you have all dependencies installed with `pip install -r requirements.txt` and that you're using Python 3.8 or higher.

**Q: How do I add new vehicles?**
A: Edit the `indian_vehicles.csv` file or upload a new CSV file through the application's sidebar.

**Q: Can I use this for cars instead of bikes?**
A: Yes! The application works with any vehicle type. Just update the data file with car information.

**Q: Are the financial calculations accurate for all banks?**
A: The calculations provide a good estimate, but actual EMI may vary based on the lender's specific policies and fees.

---

<div align="center">
Made with ❤️ for the Indian vehicle market
</div>