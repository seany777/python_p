import streamlit as st
from streamlit_js_eval import get_geolocation


import place_db
import place_api

try:
    with st.container(gap="xxsmall",key="제목"):
        st.title("바로만족")
        st.subheader("맞춤 빠른 놀거리 추천")
        st.divider()
    #위치 표시
    with st.container(gap="xsmall",key="본문"):
#위치 표시------------------------------------------------------------------#
        if_loaded=False
        cur_location = get_geolocation()
        #st.write(cur_location)
        if cur_location is not None and cur_location["coords"]["accuracy"]>=300:
            data = place_api.get_maploc(
                cur_location["coords"]["longitude"], cur_location["coords"]["latitude"]
            )
            #st.write(data)
            st.write(f"현재 위치: {data["documents"][0]["address_name"]}")
            st.write(f"현재 위치가 부정확할 수 있습니다 오차: {cur_location["coords"]["accuracy"]}")
            if_loaded=True
        elif cur_location is not None:
            data = place_api.get_maploc(
                cur_location["coords"]["longitude"], cur_location["coords"]["latitude"]
            )
            #st.write(data)
            st.write(f"현재 위치: {data["documents"][0]["address_name"]}")
            if_loaded=True
        else:
            st.write(f"현재 위치: 로딩중...")
#단계 1-----------------------------------------------------------------------#
        
        #set ss
        if "p1_state1" not in st.session_state:
            st.session_state.p1_state1=0
        if "p2_state1" not in st.session_state:
            st.session_state.p2_state1=0
        if "p2_state2" not in st.session_state:
            st.session_state.p2_state2=0
        #p1
        if if_loaded:
            with st.container(border=True,key="추천1"):
                st.subheader("취향을 반영해 놀거리를 추천할게요")  
                c1,*_,c2=st.columns([3,2,3])
                with c1:
                    random_choose=st.button('맞춤 추천',width="stretch")
                with c2:
                    own_choose=st.button('카테고리 고르기',width="stretch")

                if random_choose:
                    st.session_state.p1_state1=1
                if own_choose:
                    st.session_state.p1_state1=2
            #p2
            if st.session_state.p1_state1==1:
                with st.container(border=True,key="추천2-1"):
                    st.subheader("기록을 바탕으로 추천해드릴께요")
                    st.write("로딩중...")
                    #api로 으랏짜짜
                    st.session_state.p2_state2=place_db.load_cate()
            if st.session_state.p1_state1==2:
                with st.form(border=True,key="추천2-2"):
                    st.subheader("추천받고 싶은 카테고리 하나를 선택해주세요")
                    OPTION_PRESET={
                        "MT1":"대형마트",
                        "CS2":"편의점",
                        "CT1":"문화시설",
                        "AT4":"관광명소",
                        "AD5":"숙박",
                        "FD6":"음식점",
                        "CE7":"카페"
                    }
                    own_category=st.radio(
                        "카테고리",
                        options=list(OPTION_PRESET.keys()),
                        index=3,
                        format_func=lambda k: OPTION_PRESET[k],
                        on_change="ignore"
                    )
                    sub_but=st.form_submit_button("선택하기")
                    if sub_but:
                        st.session_state.p2_state1=1
                        st.session_state.p2_state2=own_category
            #p3
            if st.session_state.p2_state1==1:
                with st.container(border=True,key="추천3"):


            




            

except Exception as e:
    st.error("오류 발생")
    print(f"error: {e}")