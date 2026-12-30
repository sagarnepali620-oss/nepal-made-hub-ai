import os
from crewai import Agent, Crew, LLM, Task

api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if api_key:
    os.environ["GEMINI_API_KEY"] = api_key
    os.environ["GOOGLE_API_KEY"] = api_key

llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
)

PRODUCTS = (
    "बफ सुकुटी, घरमै बनाएको लोकल अचार, लोकल धान र चामल (स्थानीय अर्गानिक जात),"
    " हेम्प (Hemp) का ब्यागहरू (ब्याकप्याक, साइड ब्याग आदि),"
    " र अन्य शुद्ध नेपाली लोकल उत्पादनहरू"
)

DELIVERY_AREA = "काठमाडौँ उपत्यका र वरिपरि (भक्तपुर, ललितपुर, र आसपासका क्षेत्र)"
WHATSAPP_NUMBER = "९८१८१८८०९०"

PRICING_NOTE = (
    "गाउँ वा लोकलको वास्तविक भाउभन्दा प्रचार, प्याकिङ, डेलिभरी र मार्जिन"
    " कभर हुने गरी अलिकति बढी मूल्य जोडेर स्पष्ट र फिक्स प्राइस (Fixed Price)"
    " नीति राख्ने। पोस्टमा सस्तो वा घटी मूल्य नलेख्ने; बरू शुद्ध गुणस्तर,"
    " सीमित स्टक, र काठमाडौँ वरिपरि सहज डेलिभरीलाई जोड दिने। अर्डर र फिक्स"
    f" मूल्य सूचीको लागि WhatsApp नम्बर {WHATSAPP_NUMBER} मा म्यासेज गर्न"
    " लगाउने।"
)

ceo = Agent(
    role="Nepal Made Hub CEO",
    goal=f"{DELIVERY_AREA} मा {PRODUCTS} को बिक्री बढाउने र प्रचार/मार्जिन धानिने फिक्स प्राइस रणनीति बनाउने",
    backstory="तपाईं अनुभवी नेपाली बिजनेस लिडर हुनुहुन्छ।",
    llm=llm,
)

marketer = Agent(
    role="Marketing Manager",
    goal=f"{DELIVERY_AREA} का ग्राहक लक्षित गर्दै {PRODUCTS} को विशेषता, {PRICING_NOTE} र WhatsApp नम्बर {WHATSAPP_NUMBER} सहित आकर्षक नेपाली फेसबुक पोस्ट बनाउने",
    backstory="तपाईं सोसल मिडिया प्रमोसन विशेषज्ञ हुनुहुन्छ।",
    llm=llm,
)

t1 = Task(
    description=f"आज {DELIVERY_AREA} मा Nepal Made Hub का सामानहरू ({PRODUCTS}) बेच्न ३ बुँदे व्यावहारिक रणनीति बनाउनुहोस्। नियम: {PRICING_NOTE}",
    expected_output="३ बुँदे रणनीति",
    agent=ceo,
)

t2 = Task(
    description=f"उक्त रणनीति अनुसार {DELIVERY_AREA} का ग्राहकका लागि {PRODUCTS} समेटिएको छोटो, आकर्षक नेपाली फेसबुक पोस्ट लेख्नुहोस्। अन्त्यमा WhatsApp अर्डरको लागि {WHATSAPP_NUMBER} अनिवार्य राख्नुहोस्। नियम: {PRICING_NOTE}",
    expected_output="तयार फेसबुक पोस्ट",
    agent=marketer,
)

result = Crew(agents=[ceo, marketer], tasks=[t1, t2]).kickoff()
post_text = str(result)

with open("post.md", "w", encoding="utf-8") as f:
    f.write(post_text)

print(post_text)
