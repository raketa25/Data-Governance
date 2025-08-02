import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# Page configuration
st.set_page_config(
    page_title="DPIA Risk Assessment Tool",
    page_icon="🔒",
    layout="wide"
)

class DPIAAssessment:
    def __init__(self):
        self.risk_factors = {
            'data_sensitivity': {
                'Basic personal data (name, email)': 2,
                'Financial data': 4,
                'Health data': 5,
                'Biometric data': 5,
                'Criminal records': 5
            },
            'data_volume': {
                'Less than 1,000 records': 1,
                '1,000 - 10,000 records': 2,
                '10,000 - 100,000 records': 3,
                'More than 100,000 records': 4
            },
            'processing_purpose': {
                'Basic service delivery': 1,
                'Marketing communications': 2,
                'Behavioral analytics': 3,
                'Profiling': 4,
                'Automated decision-making': 5
            },
            'third_party_sharing': {
                'No sharing': 0,
                'EU partners only': 2,
                'Non-EU partners (adequate protection)': 3,
                'Non-EU partners (no adequate protection)': 5
            },
            'security_measures': {
                'Advanced (encryption, access controls, monitoring)': 1,
                'Standard (basic encryption, user authentication)': 2,
                'Basic (password protection only)': 4,
                'Minimal security measures': 5
            },
            'data_subject_vulnerability': {
                'General adult population': 1,
                'Employees': 2,
                'Customers with financial data': 3,
                'Children': 4,
                'Vulnerable adults': 4
            }
        }
        
        self.mitigation_strategies = {
            'High': [
                'Implement Privacy by Design principles',
                'Conduct regular security audits',
                'Establish data breach response procedures',
                'Implement advanced encryption',
                'Create detailed data retention policies',
                'Provide comprehensive staff training'
            ],
            'Medium': [
                'Review and update privacy notices',
                'Implement basic encryption',
                'Establish clear data retention periods',
                'Provide regular staff training',
                'Review third-party agreements'
            ],
            'Low': [
                'Maintain current security measures',
                'Conduct annual privacy review',
                'Update privacy notices as needed'
            ]
        }
    
    def calculate_risk_score(self, assessment_data):
        total_score = 0
        factor_scores = {}
        
        for factor, value in assessment_data.items():
            if factor in self.risk_factors and value in self.risk_factors[factor]:
                score = self.risk_factors[factor][value]
                factor_scores[factor] = score
                total_score += score
        
        # Risk classification
        if total_score <= 8:
            risk_level = 'Low'
        elif total_score <= 16:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
            
        return risk_level, total_score, factor_scores

def main():
    st.title("🔒 Data Protection Impact Assessment (DPIA) Tool")
    st.markdown("*Streamline your privacy risk assessments with automated scoring and recommendations*")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a section", [
        "DPIA Assessment", 
        "Risk Dashboard", 
        "Compliance Tracker",
        "Historical Reports"
    ])
    
    dpia = DPIAAssessment()
    
    if page == "DPIA Assessment":
        st.header("📋 New DPIA Assessment")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Project Information")
            project_name = st.text_input("Project Name", "New CRM Implementation")
            department = st.selectbox("Department", ["IT", "Marketing", "HR", "Finance", "Operations"])
            assessor = st.text_input("Assessor Name", "Your Name")
            
            st.subheader("Data Processing Details")
            data_sensitivity = st.selectbox(
                "Data Sensitivity Level",
                list(dpia.risk_factors['data_sensitivity'].keys())
            )
            
            data_volume = st.selectbox(
                "Expected Data Volume",
                list(dpia.risk_factors['data_volume'].keys())
            )
            
            processing_purpose = st.selectbox(
                "Primary Processing Purpose",
                list(dpia.risk_factors['processing_purpose'].keys())
            )
        
        with col2:
            st.subheader("Risk Factors")
            third_party_sharing = st.selectbox(
                "Third Party Data Sharing",
                list(dpia.risk_factors['third_party_sharing'].keys())
            )
            
            security_measures = st.selectbox(
                "Security Measures",
                list(dpia.risk_factors['security_measures'].keys())
            )
            
            data_subject_vulnerability = st.selectbox(
                "Data Subject Vulnerability",
                list(dpia.risk_factors['data_subject_vulnerability'].keys())
            )
            
            # Additional context
            st.subheader("Additional Context")
            legal_basis = st.selectbox(
                "Legal Basis for Processing",
                ["Consent", "Contract", "Legal Obligation", "Vital Interests", "Public Task", "Legitimate Interest"]
            )
            
            retention_period = st.selectbox(
                "Data Retention Period",
                ["Less than 1 year", "1-3 years", "3-7 years", "More than 7 years", "Indefinite"]
            )
        
        # Calculate risk when button is pressed
        if st.button("🔍 Calculate Privacy Risk", type="primary"):
            assessment_data = {
                'data_sensitivity': data_sensitivity,
                'data_volume': data_volume,
                'processing_purpose': processing_purpose,
                'third_party_sharing': third_party_sharing,
                'security_measures': security_measures,
                'data_subject_vulnerability': data_subject_vulnerability
            }
            
            risk_level, total_score, factor_scores = dpia.calculate_risk_score(assessment_data)
            
            # Display results
            st.markdown("---")
            st.header("📊 Assessment Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if risk_level == "High":
                    st.error(f"🚨 **Risk Level: {risk_level}**")
                elif risk_level == "Medium":
                    st.warning(f"⚠️ **Risk Level: {risk_level}**")
                else:
                    st.success(f"✅ **Risk Level: {risk_level}**")
            
            with col2:
                st.metric("Total Risk Score", f"{total_score}/30")
            
            with col3:
                risk_percentage = (total_score / 30) * 100
                st.metric("Risk Percentage", f"{risk_percentage:.1f}%")
            
            # Risk breakdown chart
            st.subheader("Risk Factor Breakdown")
            factor_df = pd.DataFrame(list(factor_scores.items()), columns=['Factor', 'Score'])
            fig = px.bar(factor_df, x='Score', y='Factor', orientation='h',
                        color='Score', color_continuous_scale='Reds')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Mitigation recommendations
            st.subheader("🛡️ Recommended Mitigation Strategies")
            recommendations = dpia.mitigation_strategies[risk_level]
            for i, rec in enumerate(recommendations, 1):
                st.write(f"{i}. {rec}")
            
            # Compliance checklist
            st.subheader("✅ GDPR Compliance Checklist")
            checklist_items = [
                "Privacy notice updated and accessible",
                "Legal basis for processing clearly defined",
                "Data subject rights procedures in place",
                "Data retention policy documented",
                "Security measures implemented and tested",
                "Staff training completed",
                "Third-party agreements reviewed",
                "Breach notification procedures established"
            ]
            
            for item in checklist_items:
                st.checkbox(item, key=f"checklist_{item}")
    
    elif page == "Risk Dashboard":
        st.header("📈 Privacy Risk Dashboard")
        
        # Sample data for dashboard
        sample_assessments = {
            'Project': ['CRM Implementation', 'Marketing Campaign', 'Employee Portal', 'Customer Analytics', 'Vendor Management'],
            'Department': ['IT', 'Marketing', 'HR', 'Sales', 'Procurement'],
            'Risk Level': ['High', 'Medium', 'Low', 'High', 'Medium'],
            'Risk Score': [22, 14, 8, 25, 16],
            'Status': ['In Progress', 'Completed', 'Completed', 'Needs Review', 'In Progress'],
            'Date': ['2024-01-15', '2024-01-10', '2024-01-05', '2024-01-20', '2024-01-12']
        }
        
        df = pd.DataFrame(sample_assessments)
        df['Date'] = pd.to_datetime(df['Date'])
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Assessments", len(df))
        
        with col2:
            high_risk_count = len(df[df['Risk Level'] == 'High'])
            st.metric("High Risk Projects", high_risk_count, delta=f"{high_risk_count/len(df)*100:.0f}%")
        
        with col3:
            avg_score = df['Risk Score'].mean()
            st.metric("Average Risk Score", f"{avg_score:.1f}")
        
        with col4:
            completed = len(df[df['Status'] == 'Completed'])
            st.metric("Completed Assessments", completed)
        
        # Risk level distribution
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Risk Level Distribution")
            risk_counts = df['Risk Level'].value_counts()
            fig = px.pie(values=risk_counts.values, names=risk_counts.index, 
                        color_discrete_map={'High': '#ff4444', 'Medium': '#ffaa00', 'Low': '#44aa44'})
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Department Risk Overview")
            dept_risk = df.groupby(['Department', 'Risk Level']).size().unstack(fill_value=0)
            fig = px.bar(dept_risk, barmode='stack', 
                        color_discrete_map={'High': '#ff4444', 'Medium': '#ffaa00', 'Low': '#44aa44'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Recent assessments table
        st.subheader("Recent Assessments")
        st.dataframe(df.sort_values('Date', ascending=False), use_container_width=True)
    
    elif page == "Compliance Tracker":
        st.header("📋 GDPR Compliance Tracker")
        
        # Sample compliance metrics
        compliance_metrics = {
            'Metric': [
                'Data Subject Access Requests (30-day response)',
                'Data Breach Notifications (72-hour rule)',
                'Privacy Impact Assessments Completed',
                'Staff Privacy Training Completion',
                'Third-Party Privacy Agreements Updated',
                'Privacy Policy Updates'
            ],
            'Target': [100, 100, 100, 95, 90, 100],
            'Current': [95, 88, 85, 92, 78, 100],
            'Status': ['On Track', 'Needs Attention', 'Needs Attention', 'On Track', 'Needs Attention', 'Compliant']
        }
        
        compliance_df = pd.DataFrame(compliance_metrics)
        
        # Compliance scorecard
        col1, col2, col3 = st.columns(3)
        
        with col1:
            overall_compliance = compliance_df['Current'].mean()
            st.metric("Overall Compliance Score", f"{overall_compliance:.1f}%")
        
        with col2:
            on_track = len(compliance_df[compliance_df['Status'].isin(['On Track', 'Compliant'])])
            st.metric("Compliant Areas", f"{on_track}/{len(compliance_df)}")
        
        with col3:
            needs_attention = len(compliance_df[compliance_df['Status'] == 'Needs Attention'])
            st.metric("Areas Needing Attention", needs_attention, delta=-needs_attention if needs_attention > 0 else 0)
        
        # Compliance progress chart
        st.subheader("Compliance Progress by Area")
        fig = go.Figure()
        
        for i, row in compliance_df.iterrows():
            fig.add_trace(go.Bar(
                x=[row['Current']],
                y=[row['Metric']],
                orientation='h',
                name=row['Status'],
                marker_color='green' if row['Status'] in ['On Track', 'Compliant'] else 'red'
            ))
        
        fig.update_layout(
            xaxis_title="Compliance Percentage",
            yaxis_title="Compliance Area",
            showlegend=False,
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Detailed compliance table
        st.subheader("Detailed Compliance Status")
        st.dataframe(compliance_df, use_container_width=True)
    
    elif page == "Historical Reports":
        st.header("📊 Historical Privacy Reports")
        
        # Generate sample historical data
        dates = pd.date_range(start='2023-01-01', end='2024-01-31', freq='M')
        historical_data = {
            'Month': dates,
            'Assessments Completed': np.random.randint(5, 15, len(dates)),
            'High Risk Projects': np.random.randint(1, 5, len(dates)),
            'Compliance Score': np.random.uniform(85, 98, len(dates)),
            'Data Breaches': np.random.randint(0, 3, len(dates))
        }
        
        historical_df = pd.DataFrame(historical_data)
        
        # Trend analysis
        st.subheader("Privacy Metrics Trends")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.line(historical_df, x='Month', y='Assessments Completed', 
                         title='Monthly DPIA Assessments')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(historical_df, x='Month', y='Compliance Score', 
                         title='Monthly Compliance Score')
            st.plotly_chart(fig, use_container_width=True)
        
        # Annual summary
        st.subheader("Annual Privacy Summary")
        total_assessments = historical_df['Assessments Completed'].sum()
        avg_compliance = historical_df['Compliance Score'].mean()
        total_breaches = historical_df['Data Breaches'].sum()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Assessments (2023)", total_assessments)
        
        with col2:
            st.metric("Average Compliance Score", f"{avg_compliance:.1f}%")
        
        with col3:
            st.metric("Total Data Incidents", total_breaches)

if __name__ == "__main__":
    main()