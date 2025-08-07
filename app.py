import streamlit as st
import numpy as np
from model import RealEstateModel
from utils import validate_input, format_price
import pandas as pd


# Set the page title and favicon
st.set_page_config(
    page_title="Rajdeep Chauhan - Real Estate Price Calculator",  # Replace with your desired title
    page_icon="icon.jpg",  # Replace with the path to your icon image
)

# ... your other Streamlit code ...

# Initialize the model
model = RealEstateModel()

def get_location_options():
    """Get hierarchical location options"""
    cities = {
        "Mumbai": [
            "Bandra", "Andheri", "Worli", "Juhu", "Powai", "Colaba", "Malad",
            "Goregaon", "Kandivali", "Borivali", "Chembur", "Ghatkopar", "Vikhroli",
            "Mulund", "Thane", "Navi Mumbai", "Mira Road", "Santacruz", "Khar"
        ],
        "Delhi": [
            "Connaught Place", "Dwarka", "Rohini", "Vasant Kunj", "South Extension",
            "Greater Kailash", "Hauz Khas", "Defence Colony", "Chandni Chowk",
            "Paharganj", "Karol Bagh", "Pitampura", "Janakpuri", "Lajpat Nagar",
            "Saket", "Mayur Vihar", "Punjabi Bagh", "Rajouri Garden"
        ],
        "Bangalore": [
            "Whitefield", "Indiranagar", "Koramangala", "HSR Layout", "JP Nagar",
            "Jayanagar", "Banashankari", "Electronic City", "Marathahalli",
            "Hebbal", "Yelahanka", "Bannerghatta Road", "Sarjapur Road",
            "Richmond Town", "MG Road", "Brigade Road", "Malleshwaram"
        ], "Hyderabad": [
        "Gachibowli", "Jubilee Hills", "HITEC City", "Banjara Hills", "Kukatpally",
        "Madhapur", "Secunderabad", "Kondapur", "Ameerpet", "Begumpet", "Uppal", "Dilsukhnagar", "LB Nagar", "Manikonda", "Shamshabad", "Kompally", "Miyapur", "Alwal", "Attapur", "Nizampet"
    ],
    "Chennai": [
        "Adyar", "Besant Nagar", "T Nagar", "Anna Nagar", "Mylapore", "Nungambakkam",
        "Velachery", "OMR (Old Mahabalipuram Road)", "ECR (East Coast Road)",
        "Pallavaram", "Tambaram", "Ambattur", "Porur", "Guindy", "Chrompet", "Thiruvanmiyur", "Vadapalani", "Kodambakkam", "Sholinganallur", "Perambur"
    ],
    "Kolkata": [
        "Salt Lake City", "Ballygunge", "Alipore", "New Town", "Park Street",
        "Jadavpur", "Dum Dum", "Tollygunge", "Gariahat", "Rajarhat", "Behala", "Lake Town", "Bhowanipore", "Esplanade", "Dalhousie", "Shyambazar", "Ultadanga", "Tangra", "Chandni Chowk", "Baguiati"
    ],
    "Pune": [
        "Koregaon Park", "Hinjewadi", "Viman Nagar", "Baner", "Aundh", "Kalyani Nagar",
        "Pimple Saudagar", "Wakad", "Kharadi", "Magarpatta", "Hadapsar", "Shivaji Nagar", "Deccan Gymkhana", "Kothrud", "Bibvewadi", "Katraj", "Chinchwad", "Pimpri", "Ravet", "Lohegaon"
    ],
    "Ahmedabad": [
        "SG Highway", "Prahlad Nagar", "Satellite", "Bodakdev", "Thaltej",
        "Navrangpura", "C.G. Road", "Vastrapur", "Maninagar", "Chandkheda", "Gota", "Bopal", "Science City Road", "Sola", "Naroda", "Nikol", "Vatva", "Odhav", "Paldi", "Ellisbridge"
    ],
    "Surat": [
        "Vesu", "Adajan", "Piplod", "City Light", "Pal", "Athwa", "Utran",
        "Dumas Road", "Majura", "Rander", "Katargam", "Varachha", "Mota Varachha", "Pandesara", "Sachin", "Hazira", "Olpad", "Kamrej", "Bardoli", "Navsari"
    ],
    "Jaipur": [
        "C Scheme", "Malviya Nagar", "Vaishali Nagar", "Tonk Road", "Civil Lines",
        "Mansarovar", "Jagatpura", "Bani Park", "Lalkothi", "Sodala", "Shyam Nagar", "Vidhyadhar Nagar", "Sitapura", "Ajmer Road", "Durgapura", "Raja Park", "Bapu Nagar", "Jhotwara", "Patrakar Colony", "Tilak Nagar"
    ],
    "Lucknow": [
        "Gomti Nagar", "Hazratganj", "Indira Nagar", "Aliganj", "Vikas Nagar",
        "Aminabad", "Chowk", "Alambagh", "Telibagh", "Chinhat", "Jankipuram", "Mahanagar", "Rajajipuram", "Sadar Bazaar", "Ashiyana", "Kursi Road", "Faizabad Road", "Sitapur Road", "Rae Bareli Road", "Kanpur Road"
    ],
    "Kanpur": [
        "Arya Nagar", "Swaroop Nagar", "Civil Lines", "Kakadeo", "Kidwai Nagar",
        "Govind Nagar", "Shyam Nagar", "Vijay Nagar", "Nawabganj", "Barra", "Chakeri", "Jajmau", "Kalyanpur", "Armapur", "Bithoor", "Ratan Lal Nagar", "Indira Nagar", "Saket Nagar", "Pandu Nagar", "Anand Bagh"
    ],
    "Nagpur": [
        "Civil Lines", "Dharampeth", "Ramdaspeth", "Wardha Road", "Bajaj Nagar",
        "Manish Nagar", "Somalwada", "Trimurti Nagar", "Hingna Road", "Koradi Road", "Besa", "Beltarodi", "Narendra Nagar", "Hudkeshwar", "Jaripatka", "Itwari", "Sitabuldi", "Gokulpeth", "Pratap Nagar", "Mhalgi Nagar"
    ],
    "Indore": [
        "Vijay Nagar", "AB Road", "Nipania", "Scheme No. 78", "LIG Colony",
        "MG Road", "Old Palasia", "New Palasia", "Bhawarkua", "Rajendra Nagar", "Ring Road", "Khajrana", "Airport Road", "Super Corridor", "Ujjain Road", "Dewas Naka", "Pipliyahana", "Anand Nagar", "Sudama Nagar", "Banganga"
    ],
    "Thane": [
        "Hiranandani Estate", "Vasant Vihar", "Manpada", "Kasarvadavali", "Majiwada",
        "Lokhandwala", "Owale", "Kalwa", "Naupada", "Pokhran Road", "Yeoor Hills", "Balkum", "Kolshet", "Waghbil", "Dombivli", "Kalyan", "Ambernath", "Badlapur", "Mumbra", "Bhiwandi"
    ],
    "Visakhapatnam": [
        "MVP Colony", "Dwaraka Nagar", "Siripuram", "Rushikonda", "Madhurawada",
        "Seethammadhara", "Akkayyapalem", "Gajuwaka", "Pothinamallayya Palem", "Beach Road", "Kancharapalem", "Maddilapalem", "Yarada", "Simhachalam", "Pendurthi", "Anakapalle", "Bheemili", "Tagarapuvalasa", "NAD Kotha Road", "Gopalapatnam"
    ],
    "Pimpri-Chinchwad": [
        "Pimple Saudagar", "Wakad", "Hinjewadi", "Ravet", "Tathawade", "Pimple Gurav",
        "Rahatani", "Chinchwad", "Pimpri", "Akurdi", "Nigdi", "Dapodi", "Bhosari", "Kiwale", "Thergaon", "Sangvi", "Kalewadi", "Punawale", "Walhekarwadi", "Rupee Nagar"
    ],
        # ... [Additional cities and areas]
    }
    return cities

def main():
    st.title("Indian Real Estate Price Predictor")
    st.write("Enter property details to get current and future price predictions with investment analysis")

    # Get location data
    cities = get_location_options()
    
       # Initialize session state for selected city if not present
    if 'selected_city' not in st.session_state:
        st.session_state.selected_city = list(cities.keys())[0]
    if 'area_selectbox_enabled' not in st.session_state:
        st.session_state.area_selectbox_enabled = False

    # Input form
    with st.form("property_form"):
        col1, col2 = st.columns(2)

        with col1:
            square_feet = st.number_input(
                "Square Footage (sq ft)",
                min_value=100,
                max_value=10000,
                value=1000,
                help="Total carpet area in square feet"
            )

            bedrooms = st.number_input(
                "Number of Bedrooms",
                min_value=1,
                max_value=10,
                value=2,
                help="Number of bedrooms"
            )

        with col2:
            bathrooms = st.number_input(
                "Number of Bathrooms",
                min_value=1.0,
                max_value=7.0,
                value=2.0,
                step=0.5,
                help="Number of bathrooms"
            )

            age = st.number_input(
                "Property Age (years)",
                min_value=0,
                max_value=100,
                value=5,
                help="Age of the property in years"
            )

        # Location selection
        st.subheader("Location Details")

        # City selection
        selected_city = st.selectbox(
            "Select City",
            options=list(cities.keys()),
            help="Choose the city where the property is located",
        )
        
         # Investment timeframe
        st.subheader("Filter based on city")

        submitted_city = st.form_submit_button("Filter based on city")
        
        if submitted_city:
            st.session_state.area_selectbox_enabled = True
            st.write(f"City selected: {selected_city}")
            # st.write(f"Areas in {selected_city}: {cities[selected_city]}")
        

        # Area selection based on city
        selected_area = st.selectbox(
            "Select Area",
            options=cities[selected_city],
            help="Choose the specific area for most accurate prediction",
            disabled=not st.session_state.area_selectbox_enabled
        )

        location_quality = st.slider(
            "Location Rating",
            min_value=1,
            max_value=10,
            value=5,
            help="Rate the location (1: Basic, 10: Premium)"
        )

        # Investment timeframe
        st.subheader("Investment Analysis")
        investment_years = st.slider(
            "Investment Horizon (Years)",
            min_value=1,
            max_value=10,
            value=5,
            help="Select the number of years you plan to hold the investment"
        )

        submitted = st.form_submit_button("Analyze Property")

    if submitted:
        input_data = {
            'square_feet': square_feet,
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'age': age,
            'city': selected_city,
            'area': selected_area,
            'location_quality': location_quality,
            'investment_years': investment_years
        }

        if validate_input(input_data):
            try:
                with st.spinner("Analyzing market data and calculating predictions..."):
                    # Get predictions and market analysis
                    current_prediction, future_predictions, market_analysis = model.predict_with_future(input_data)

                    # Display results in tabs
                    tab1, tab2, tab3 = st.tabs(["Current Valuation", "Future Projections", "Investment Analysis"])

                    with tab1:
                        st.subheader("Current Market Value")
                        st.metric(
                            label="Estimated Value (INR)",
                            value=format_price(current_prediction)
                        )

                        # Display market insights
                        st.subheader("Market Insights")
                        st.write(market_analysis['market_summary'])

                        # Recent news affecting property values
                        st.subheader("Recent Market News")
                        for news in market_analysis['recent_news'][:3]:
                            st.write(f"• {news}")

                    with tab2:
                        st.subheader("Price Projections")
                        predictions_df = pd.DataFrame({
                            'Year': [f"Year {year}" for year in range(1, investment_years + 1)],
                            'Predicted Price': [format_price(price) for price in future_predictions],
                            'Annual Growth': [f"+{((price/current_prediction)**(1/year) - 1) * 100:.1f}%" 
                                           for year, price in enumerate(future_predictions, 1)]
                        })
                        st.table(predictions_df)

                    with tab3:
                        st.subheader("Investment Analysis")

                        # ROI Analysis
                        roi_df = pd.DataFrame({
                            'Metric': ['Total Appreciation', 'Average Annual Return', 'Risk Score'],
                            'Value': [
                                f"{((future_predictions[-1]/current_prediction - 1) * 100):.1f}%",
                                f"{((future_predictions[-1]/current_prediction)**(1/investment_years) - 1) * 100:.1f}%",
                                f"{market_analysis['risk_score']}/10"
                            ]
                        })
                        st.table(roi_df)

                        # Market factors
                        st.subheader("Key Market Factors")
                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric("Development Score", f"{market_analysis['development_score']}/10")
                            st.metric("Infrastructure Score", f"{market_analysis['infrastructure_score']}/10")

                        with col2:
                            st.metric("Rental Yield", f"{market_analysis['rental_yield']:.1f}%")
                            st.metric("Liquidity Score", f"{market_analysis['liquidity_score']}/10")

                        # Area development plans
                        st.subheader("Upcoming Developments")
                        for development in market_analysis['upcoming_developments']:
                            st.write(f"• {development}")

            except Exception as e:
                st.error(f"An error occurred during analysis: {str(e)}")
        else:
            st.error("Please check your input values and try again.")

if __name__ == "__main__":
    main()