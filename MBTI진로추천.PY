import streamlit as st

st.set_page_config(
    page_title="MBTI 진로 추천",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 MBTI 기반 진로 추천")
st.markdown("### 나의 MBTI에 어울리는 진로를 찾아보자!")
st.write("MBTI를 선택하면 추천 진로와 관련 학과를 알려줄게 😊")

career_data = {
    "INTJ": [
        {
            "job": "🧠 데이터 과학자",
            "major": "인공지능학과, 데이터사이언스학과, 컴퓨터공학과",
            "personality": "분석적이고 전략적으로 생각하는 사람에게 잘 맞아."
        },
        {
            "job": "📈 경영 컨설턴트",
            "major": "경영학과, 경제학과",
            "personality": "문제를 체계적으로 해결하고 계획 세우는 걸 좋아하는 사람에게 추천!"
        }
    ],
    "INTP": [
        {
            "job": "💻 소프트웨어 개발자",
            "major": "컴퓨터공학과, 소프트웨어학과",
            "personality": "논리적인 사고와 새로운 아이디어를 좋아하는 사람에게 적합해."
        },
        {
            "job": "🔬 연구원",
            "major": "물리학과, 화학과, 생명과학과",
            "personality": "탐구심이 많고 궁금한 것을 끝까지 파고드는 사람에게 잘 맞아."
        }
    ],
    "ENTJ": [
        {
            "job": "🏢 CEO 및 기업가",
            "major": "경영학과, 경제학과",
            "personality": "리더십이 강하고 목표 달성을 중요하게 생각하는 사람에게 추천!"
        },
        {
            "job": "⚖️ 변호사",
            "major": "법학과",
            "personality": "논리적으로 설득하고 문제를 해결하는 데 강한 사람에게 적합해."
        }
    ],
    "ENTP": [
        {
            "job": "📢 마케팅 기획자",
            "major": "광고홍보학과, 경영학과",
            "personality": "창의적인 아이디어가 많고 새로운 도전을 즐기는 사람에게 추천!"
        },
        {
            "job": "🚀 스타트업 창업가",
            "major": "경영학과, 창업학과",
            "personality": "도전 정신이 강하고 변화를 즐기는 사람에게 잘 맞아."
        }
    ],
    "INFJ": [
        {
            "job": "🩺 상담심리사",
            "major": "심리학과, 상담학과",
            "personality": "공감 능력이 뛰어나고 사람을 돕는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "✍️ 작가",
            "major": "국어국문학과, 문예창작학과",
            "personality": "깊이 있는 생각과 상상력이 풍부한 사람에게 추천!"
        }
    ],
    "INFP": [
        {
            "job": "🎨 디자이너",
            "major": "시각디자인학과, 산업디자인학과",
            "personality": "창의적이고 감수성이 풍부한 사람에게 잘 맞아."
        },
        {
            "job": "📚 작가",
            "major": "문예창작학과, 국어국문학과",
            "personality": "자신만의 생각을 글로 표현하는 것을 좋아하는 사람에게 추천!"
        }
    ],
    "ENFJ": [
        {
            "job": "👩‍🏫 교사",
            "major": "교육학과, 국어교육과",
            "personality": "사람을 이끌고 성장시키는 데 보람을 느끼는 사람에게 적합해."
        },
        {
            "job": "🤝 인사담당자",
            "major": "경영학과, 심리학과",
            "personality": "사람과의 관계를 중요하게 생각하는 사람에게 추천!"
        }
    ],
    "ENFP": [
        {
            "job": "🎤 방송인",
            "major": "미디어커뮤니케이션학과",
            "personality": "에너지가 넘치고 사람들과 소통하는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "📱 콘텐츠 크리에이터",
            "major": "영상학과, 미디어학과",
            "personality": "창의력이 풍부하고 새로운 시도를 즐기는 사람에게 추천!"
        }
    ],
    "ISTJ": [
        {
            "job": "📊 회계사",
            "major": "회계학과, 경영학과",
            "personality": "꼼꼼하고 책임감이 강한 사람에게 적합해."
        },
        {
            "job": "🏛️ 공무원",
            "major": "행정학과",
            "personality": "원칙을 중요하게 생각하고 성실한 사람에게 추천!"
        }
    ],
    "ISFJ": [
        {
            "job": "🏥 간호사",
            "major": "간호학과",
            "personality": "배려심이 많고 책임감이 강한 사람에게 적합해."
        },
        {
            "job": "👶 사회복지사",
            "major": "사회복지학과",
            "personality": "사람을 돕는 데 보람을 느끼는 사람에게 추천!"
        }
    ],
    "ESTJ": [
        {
            "job": "👔 경영 관리자",
            "major": "경영학과",
            "personality": "조직을 체계적으로 운영하는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "🚓 경찰관",
            "major": "경찰행정학과",
            "personality": "책임감이 강하고 규칙을 중요하게 생각하는 사람에게 추천!"
        }
    ],
    "ESFJ": [
        {
            "job": "💁 승무원",
            "major": "항공서비스학과",
            "personality": "친절하고 사람들과 소통하는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "🏫 교사",
            "major": "교육학과",
            "personality": "다른 사람을 돕고 가르치는 것을 좋아하는 사람에게 추천!"
        }
    ],
    "ISTP": [
        {
            "job": "🔧 기계 엔지니어",
            "major": "기계공학과",
            "personality": "문제를 직접 해결하는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "✈️ 항공정비사",
            "major": "항공정비학과",
            "personality": "실습과 기술을 배우는 것을 좋아하는 사람에게 추천!"
        }
    ],
    "ISFP": [
        {
            "job": "🎨 일러스트레이터",
            "major": "시각디자인학과",
            "personality": "예술적 감각이 뛰어나고 자유로운 사람에게 적합해."
        },
        {
            "job": "📷 사진작가",
            "major": "사진영상학과",
            "personality": "감성을 표현하는 것을 좋아하는 사람에게 추천!"
        }
    ],
    "ESTP": [
        {
            "job": "💼 영업 전문가",
            "major": "경영학과",
            "personality": "활동적이고 사람을 만나는 것을 좋아하는 사람에게 적합해."
        },
        {
            "job": "⚽ 스포츠 마케터",
            "major": "스포츠산업학과",
            "personality": "도전 정신이 강하고 실행력이 뛰어난 사람에게 추천!"
        }
    ],
    "ESFP": [
        {
            "job": "🎭 배우",
            "major": "연극영화학과",
            "personality": "밝고 표현력이 풍부한 사람에게 적합해."
        },
        {
            "job": "🎤 행사 기획자",
            "major": "이벤트학과, 관광학과",
            "personality": "사람들과 함께하는 활동을 좋아하는 사람에게 추천!"
        }
    ]
}

mbti = st.selectbox(
    "📝 MBTI를 선택해줘!",
    list(career_data.keys())
)

if st.button("✨ 진로 추천 받기"):
    st.success(f"{mbti} 유형에게 어울리는 진로를 소개할게!")

    for idx, career in enumerate(career_data[mbti], start=1):
        st.subheader(f"🌟 추천 진로 {idx}: {career['job']}")
        st.write(f"🎓 **추천 학과:** {career['major']}")
        st.write(f"💡 **어울리는 성격:** {career['personality']}")
        st.markdown("---")

    st.balloons()
    st.info("😊 MBTI는 참고용일 뿐! 가장 중요한 건 네가 좋아하고 잘할 수 있는 일을 찾는 거야!")
