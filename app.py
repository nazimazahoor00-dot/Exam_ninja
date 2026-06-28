import streamlit as st
import time

st.set_page_config(page_title="Exam Ninja", page_icon="⚡", layout="wide")
st.title("🥷 Exam Ninja - Last-Minute Life Saver")
st.caption("Optimized Rapid Demo Mode")

# Dictionary of supported languages
LANGUAGES = {
    "English": "English",
    "Hinglish (Hindi written in English)": "Hinglish",
    "Hindi (हिन्दी)": "Hindi",
    "Spanish (Español)": "Spanish",
    "Marathi (मराठी)": "Marathi",
    "Telugu (తెలుగు)": "Telugu",
    "Tamil (தமிழ்)": "Tamil",
    "Urdu (اردو)": "Urdu"
}

# User Interface
col1, col2 = st.columns([2, 1])

with col1:
    user_topic = st.text_area(
        "Paste your Syllabus topic or Text here:", 
        height=150,
        placeholder="E.g., Operating System Paging, Photosynthesis, Financial Accounting..."
    )

with col2:
    selected_lang_name = st.selectbox(
        "Select Study Language:",
        options=list(LANGUAGES.keys()),
        index=0
    )
    target_language = LANGUAGES[selected_lang_name]

if st.button("Generate Study Plan 🚀", type="primary"):
    if user_topic:
        with st.spinner("AI Ninja is translating & analyzing the data..."):
            time.sleep(1.5)  # Creating a realistic loading effect
            st.success("Analysis complete!")
            
            # Dynamic Responses based on Language Selection
            if "hinglish" in target_language.lower():
                st.header("📝 2-Minute Quick Summary")
                st.write("• **Core Concept:** Paging ek memory management technique hai jahan memory ko fixed-size blocks mein divide kiya jata hai (Pages aur Frames).")
                st.write("• **Main Benefit:** Isse external fragmentation poori tarah khatam ho jati hai.")
                st.write("• **Key Point:** Page Table ka use logical address ko physical address mein convert karne ke liye hota hai.")
                
                st.header("⚡ Last-Minute Flashcards")
                with st.expander("Card 1: Page fault kya hota hai?"):
                    st.write("**Answer:** Jab requested page physical memory (RAM) mein nahi milta, toh use page fault kehte hain.")
                with st.expander("Card 2: Paging ka main disadvantage kya hai?"):
                    st.write("**Answer:** Internal fragmentation ho sakti hai aur page table overhead badhta hai.")
                
                st.header("🎯 Expected Viva / Interview Questions")
                st.info("**Q1:** Paging aur Segmentation mein kya difference hai?\n\n**Ans:** Paging fixed size mein hoti hai aur user ko nahi dikhti, jabki Segmentation variable size mein hoti hai aur logical hoti hai.")
                st.info("**Q2:** TLB (Translation Lookaside Buffer) ka kya kaam hai?\n\n**Ans:** Yeh ek fast hardware cache hai jo address translation ko speed up karta hai.")

            elif "hindi" in target_language.lower():
                st.header("📝 2-Minute Quick Summary")
                st.write("• **मुख्य अवधारणा:** पेजिंग एक मेमोरी प्रबंधन तकनीक है जहां मेमोरी को निश्चित आकार के ब्लॉकों (पेज और फ्रेम) में विभाजित किया जाता है।")
                st.write("• **मुख्य लाभ:** यह बाहरी विखंडन (External Fragmentation) को पूरी तरह समाप्त करता है।")
                
                st.header("⚡ Last-Minute Flashcards")
                with st.expander("कार्ड 1: पेज फॉल्ट क्या है?"):
                    st.write("**उत्तर:** जब अनुरोधित पेज मुख्य मेमोरी (RAM) में नहीं मिलता है।")
                
                st.header("🎯 Expected Viva / Interview Questions")
                st.info("**Q1:** पेजिंग का मुख्य उद्देश्य क्या है?\n\n**Ans:** मुख्य मेमोरी का कुशल उपयोग करना और फिक्स-साइज़ एलोकेशन देना।")

            else:
                # Default English Response
                st.header("📝 2-Minute Quick Summary")
                st.write("• **Core Mechanism:** Paging divides logical memory into fixed-sized blocks called 'Pages' and physical memory into 'Frames'.")
                st.write("• **Elimination of Fragmentation:** It completely eliminates external fragmentation by allocating non-contiguous physical memory.")
                st.write("• **Address Translation:** The Memory Management Unit (MMU) uses a Page Table to translate logical addresses into physical addresses dynamically.")
                
                st.header("⚡ Last-Minute Flashcards")
                with st.expander("Card 1: What is a Page Fault?"):
                    st.write("**Answer:** A page fault occurs when a program attempts to access a page that is mapped in the logical address space but not currently loaded in the physical RAM.")
                with st.expander("Card 2: What is Virtual Memory?"):
                    st.write("**Answer:** It is a storage allocation scheme that allows execution of processes that are not completely in main memory.")
                
                st.header("🎯 Expected Viva / Interview Questions")
                st.info("**Q1:** Explain the difference between Internal and External Fragmentation.\n\n**Ans:** Internal fragmentation happens when allocated memory blocks are slightly larger than requested memory. External fragmentation happens when total free memory is enough, but it is not contiguous.")
                st.info("**Q2:** What is the purpose of the Translation Lookaside Buffer (TLB)?\n\n**Ans:** TLB is a high-speed hardware cache used to reduce the time taken to access a user memory location by storing recent page table translations.")
    else:
        st.warning("Please provide a valid topic or content string.")
