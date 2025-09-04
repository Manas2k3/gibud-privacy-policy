# app.py
"""
GI-Bud Privacy Policy & Terms Streamlit App (Plain Text Version)

How to use:
1. Save this file as `app.py`.
2. Install Streamlit: `pip install streamlit`.
3. Run locally: `streamlit run app.py` to preview.
4. Deploy on Streamlit Cloud or another host for a public URL.
5. Use the public HTTPS URL as your Google Play privacy policy URL.
"""

import streamlit as st

st.set_page_config(page_title="GI-Bud — Privacy Policy & Terms", page_icon="🔒", layout="wide")

# --- Styles ---
st.markdown(
    """
    <style>
    .policy-container {max-width:900px; margin: 0 auto; padding: 30px 20px; font-family: Georgia, 'Times New Roman', Times, serif;}
    h1 {color: #2d5d54; font-size:42px; margin-bottom:10px;}
    h2 {color:#2d5d54; margin-top:28px;}
    .small {font-size:14px; color: #555}
    .section {margin-top:18px;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Content ---
with st.container():
    st.markdown('<div class="policy-container">', unsafe_allow_html=True)

    st.markdown('<h1>Privacy Policy</h1>', unsafe_allow_html=True)
    st.markdown('<div class="small">Last Updated: May 2024</div>', unsafe_allow_html=True)

    st.markdown("### 1. Introduction")
    st.write("Welcome to BabyCue Pvt. Ltd. We are committed to protecting your privacy and ensuring the security of your personal information. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you use our health survey service. Please take a look at this Privacy Policy carefully. You consent to the practices described in this policy by using the App.")

    st.markdown("### 2. Information We Collect")
    st.subheader("2.1 Personal Information")
    st.write("- Contact Information: Such as your name, email address, and phone number.")
    st.write("- Demographic Information: Such as your age, gender, and location.")
    st.write("- Health Information: Your health status, medical history, and responses to survey questions.")

    st.subheader("2.2 Usage Data")
    st.write("- Device Information: Your device’s type, operating system, and unique device identifiers.")
    st.write("- Log Data: Your IP address, browser type, access times, and pages viewed.")

    st.subheader("2.3 Cookies and Tracking Technologies")
    st.write("We may use cookies and similar tracking technologies to track the activity on our App and hold certain information.")

    st.markdown("### 3. How We Use Your Information")
    st.write("We use the information we collect for various purposes, including:")
    st.write("- To provide and maintain the App.")
    st.write("- To improve, personalise, and expand our App.")
    st.write("- To understand and analyse how you use our App.")
    st.write("- To develop new products, services, features, and functionality.")
    st.write("- To communicate with you, including sending you updates, security alerts, and support messages.")
    st.write("- To process your transactions and manage your orders.")
    st.write("- To conduct research and analysis, including health-related studies and surveys.")
    st.write("- To comply with legal obligations and protect our legal rights.")

    st.markdown("### 4. How We Share Your Information")
    st.write("- With Service Providers: We may share your information with third-party service providers who perform services on our behalf, such as data analysis, email delivery, and hosting services.")
    st.write("- For Legal Reasons: We may disclose your information if required to do so by law or in response to valid requests by public authorities (e.g., a court or a government agency).")
    st.write("- With Your Consent: We may share your information with other parties if you provide us with prior consent to do so.")

    st.markdown("### 5. Data Security")
    st.write("We implement appropriate technical and organizational measures to protect the security of your personal information. However, please note that no method of transmission over the Internet or method of electronic storage is 100% secure.")

    st.markdown("### 6. Your Data Protection Rights")
    st.write("Depending on your location, you may have the following rights regarding your personal information:")
    st.write("- Access: The right to access and receive a copy of your personal information.")
    st.write("- Rectification: The right to request corrections to any inaccurate or incomplete information.")
    st.write("- Erasure: The right to request the deletion of your personal information.")
    st.write("- Restriction: The right to request the restriction of the processing of your personal information.")
    st.write("- Objection: The right to object to our processing of your personal information.")
    st.write("- Data Portability: The right to request the transfer of your personal information to another organization.")
    st.write("To exercise these rights, please write to us at: babycuepvtltd@gmail.com")

    st.markdown("### 7. Children’s Privacy")
    st.write("Our App is not intended for children under the age of 13. We do not knowingly collect personally identifiable information from children under 13. If you believe we have collected such information, please contact us immediately.")

    st.markdown("### 8. Changes to This Privacy Policy")
    st.write("We may update this Privacy Policy from time to time. We will notify you of any changes by posting the new Privacy Policy on this page and updating the ‘Last Updated’ date at the top. You are advised to review this Privacy Policy periodically for any changes.")

    st.markdown("### 9. Contact Us")
    st.write("If you have any questions about this Privacy Policy, please contact us:")
    st.write("Email: info@babycue.in")
    st.write("Address: 108-C, KIIT TBI, Campus 11, KIIT University, Patia, Bhubaneswar, Odisha 751024")
    st.write("Thank you for using GI BUD. Your privacy and trust are important to us.")

    st.markdown("## Terms and Conditions")
    st.write("Last Updated: May 2024")

    st.markdown("### 1. Overview")
    st.write("We strive to ensure our customers are satisfied with their purchases. If you are not completely satisfied with your purchase, we are here to help. This Refund Policy outlines the terms and conditions under which you may be eligible for a refund.")

    st.markdown("### 2. Eligibility for Refunds")
    st.write("To be eligible for a refund, the following conditions must be met:")
    st.write("- The item must be returned within 30 days of the purchase date.")
    st.write("- The item must be unused and in the same condition that you received it.")
    st.write("- The item must be in the original packaging.")
    st.write("- A receipt or proof of purchase is required.")

    st.markdown("### 3. Non-Refundable Items")
    st.write("Certain types of items are exempt from being returned, including:")
    st.write("- Any Service charges levied against Your Gut Health Report Generation from GI BUD application.")

    st.markdown("### 4. Refund Process")
    st.write("To initiate a refund, please follow these steps:")
    st.write("1. Contact Us: Email our customer service team at info@babycue.in with your order details and reason for the return.")
    st.write("2. Return Authorization: We will review your request and provide you with a return authorization number and instructions on how to return your item.")
    st.write("3. Shipping: Shipping costs are non-refundable.")

    st.markdown("### 5. Processing Refunds")
    st.write("Once your return is received and inspected, we will notify you of the approval or rejection of your refund. If approved, your refund will be processed, and a credit will automatically be applied to your original method of payment within 7-10 business days.")

    st.markdown("### 6. Late or Missing Refunds")
    st.write("If you haven’t received a refund yet, please:")
    st.write("- Check your bank account again.")
    st.write("- Contact your credit card company; it may take some time before your refund is officially posted.")
    st.write("- Contact your bank; there is often some processing time before a refund is posted.")
    st.write("If you’ve done all of this and still have not received your refund, please contact us at info@babycue.in.")

    st.markdown("### 7. Exchanges")
    st.write("We only replace items if they are defective or damaged. If you need to exchange it for the same item, contact us at info@babycue.in")

    st.markdown("### 8. Contact Information")
    st.write("Email: info@babycue.in")
    st.write("Phone: +91 8637221566")
    st.write("Address: 108-C, KIIT TBI, Campus 11, KIIT University, Patia, Bhubaneswar, Odisha 751024")

    st.write("By making a purchase, you agree to this Refund Policy. We reserve the right to update or change our Refund Policy at any time, and you should check this Refund Policy periodically. If we make any significant changes, we will notify you either through the email address you have provided us or by placing a prominent notice on our application.")

    st.markdown("# BabyCue Pvt. Ltd.")

    st.markdown('</div>', unsafe_allow_html=True)

# End of file
