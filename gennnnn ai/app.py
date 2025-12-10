import streamlit as st
from summa.keywords import keywords

def extract_keywords(text):
    """
    Function to extract keywords from text using Gensim
    """
    return keywords(text)

def main():
    # Set page title and favicon
    st.set_page_config(page_title="Keyword Extraction App", page_icon=":key:")

    # Page title and description
    st.title("Keyword Extraction App")
    st.write("Enter your text in the box below and click the button to extract keywords.")

    # Text input
    text_input = st.text_area("Enter your text here:", height=200)

    # Button to extract keywords
    if st.button("Extract Keywords"):
        if text_input:
            # Extract keywords
            extracted_keywords = extract_keywords(text_input)
            
            # Display keywords in a formatted list
            st.subheader("Keywords:")
            # Gensim returns a string of keywords separated by newlines
            keywords_list = extracted_keywords.split('\n')
            for keyword in keywords_list:
                st.write("- " + keyword)
        else:
            st.warning("Please enter some text before extracting keywords.")

if __name__ == "__main__":
    main()
