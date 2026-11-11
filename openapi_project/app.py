import streamlit as st
from streamlit_js_eval import get_geolocation
import pandas as pd

import place_db
import place_api

try:
    with st.container(gap="xxsmall", key="제목"):
        st.title("바로만족")
        st.subheader("맞춤 빠른 놀거리 추천")
        st.divider()
    # 위치 표시
    with st.container(gap="xsmall", key="본문"):
        # 위치 표시------------------------------------------------------------------#
        if_loaded = False
        if "cur_location" not in st.session_state:
            st.session_state.cur_location = None
        if "p0_state1" not in st.session_state:
            st.session_state.p0_state1 = 0
        if st.session_state.cur_location==None:
            st.session_state.cur_location = get_geolocation()
        #st.write(st.session_state.cur_location)
        if (
            st.session_state.cur_location is not None
            and st.session_state.cur_location["coords"]["accuracy"] >= 300
        ):
            data = place_api.get_maploc(
                st.session_state.cur_location["coords"]["longitude"],
                st.session_state.cur_location["coords"]["latitude"],
            )
            # st.write(data)
            st.write(f"현재 위치: {data["documents"][0]["address_name"]}")
            st.write(
                f"현재 위치가 부정확할 수 있습니다 오차: {st.session_state.cur_location["coords"]["accuracy"]}"
            )
            if_loaded = True
        elif st.session_state.cur_location is not None:
            data = place_api.get_maploc(
                st.session_state.cur_location["coords"]["longitude"],
                st.session_state.cur_location["coords"]["latitude"],
            )
            #st.write(data)
            st.write(f"현재 위치: {data["documents"][0]["address_name"]}")
            if_loaded = True
        else:
            st.write(f"현재 위치: 로딩중...")

        change_loc = st.button("위치 바꾸기")
        if change_loc or st.session_state.p0_state1 == 1:
            st.session_state.p0_state1 = 1
            with st.container(border=True, key="위치"):
                x_input = st.number_input("경도", format="%.14f")
                y_input = st.number_input("위도", format="%.14f")
                sub_but_2 = st.button("확인")
                sub_but_3 = st.button("현재 위치 가져오기")
                if sub_but_2:
                    st.session_state.p0_state1 = 0
                    st.session_state.cur_location = {
                        "coords": {
                            "longitude": y_input,
                            "latitude": x_input,
                            "accuracy": 0,
                        }
                    }
                    st.rerun()
                if sub_but_3:
                    st.session_state.p0_state1 = 0
                    st.session_state.cur_location = get_geolocation()

        # 단계 1-----------------------------------------------------------------------#

        # set ss
        if "init_db" not in st.session_state:
            st.session_state.init_db = True
            place_db.init_db()
        if "p1_state1" not in st.session_state:
            st.session_state.p1_state1 = 0
        if "p2_state1" not in st.session_state:
            st.session_state.p2_state1 = 0
        if "p2_state2" not in st.session_state:
            st.session_state.p2_state2 = 0
        if "p2_state3" not in st.session_state:
            st.session_state.p2_state3 = 0
        if "p3_state1" not in st.session_state:
            st.session_state.p3_state1 = 0
        NUMBER_EMOJI = [0, "➀", "➁", "➂", "➃", "➄", "➅", "➆"]
        sel_array = [0, 0, 0, 0, 0, 0, 0, 0]
        total_sugg = 0
        recommended = 0
        # p1
        if if_loaded:
            with st.container(border=True, key="추천1"):
                st.subheader("취향을 반영해 놀거리를 추천할게요")
                c1, *_, c2 = st.columns([3, 2, 3])
                with c1:
                    random_choose = st.button("맞춤 추천", width="stretch")
                with c2:
                    own_choose = st.button("카테고리 고르기", width="stretch")

                if random_choose:
                    st.session_state.p1_state1 = 1
                if own_choose:
                    st.session_state.p1_state1 = 2
            # p2
            if st.session_state.p1_state1 == 1:
                with st.container(border=True, key="추천2-1"):
                    st.subheader("기록을 바탕으로 추천해드릴께요")
                    st.write("로딩중...")
                    # api로 으랏짜짜
                    st.session_state.p2_state2 = place_db.load_cate()
                    #st.write(st.session_state.p2_state2)
                    st.session_state.p2_state1 = 1
                    st.session_state.p2_state3=1
                    #if st.session_state.p2_state2 != 0:
                        #st.write(st.session_state.p2_state2)

            if st.session_state.p1_state1 == 2:
                with st.form(border=True, key="추천2-2"):
                    st.subheader("추천받고 싶은 카테고리 하나를 선택해주세요")
                    OPTION_PRESET = {
                        "MT1": "대형마트",
                        "CS2": "편의점",
                        "CT1": "문화시설",
                        "AT4": "관광명소",
                        "AD5": "숙박",
                        "FD6": "음식점",
                        "CE7": "카페",
                    }
                    own_category = st.radio(
                        "카테고리",
                        options=list(OPTION_PRESET.keys()),
                        index=3,
                        format_func=lambda k: OPTION_PRESET[k],
                        on_change="ignore",
                    )
                    sub_but = st.form_submit_button("선택하기")
                    if sub_but:
                        st.session_state.p2_state1 = 1
                        st.session_state.p2_state2 = own_category
            # p3
            if st.session_state.p2_state1 == 1:
                with st.container(border=True, key="추천3"):
                    recommended = place_api.search_by_cate(
                        st.session_state.cur_location["coords"]["longitude"],
                        st.session_state.cur_location["coords"]["latitude"],
                        st.session_state.p2_state2,
                    )
                    #st.write(recommended)
                    if recommended["meta"]["total_count"] <= 0:
                        st.write("검색결과 없음")
                        if st.session_state.p2_state3==1:
                            st.session_state.p2_state1=0
                            st.rerun()
                    else:
                        if recommended["meta"]["total_count"] >= 5:
                            total_sugg = 5
                        else:
                            total_sugg = recommended["meta"]["total_count"]
                        for i in range(0, total_sugg, 1):
                            with st.container(
                                border=True,
                                key=recommended["documents"][i]["place_name"],
                            ):
                                st.subheader(
                                    f"{NUMBER_EMOJI[i+1]} {recommended["documents"][i]["place_name"]}"
                                )
                                st.write(
                                    "위치: ",
                                    recommended["documents"][i]["address_name"],
                                )
                                st.write(
                                    "url: ",
                                    f"[{recommended["documents"][i]["place_url"]}]({recommended["documents"][i]["place_url"]})",
                                )
                                sel_array[i] = st.button(
                                    "여기로 갈게요!", key=i + total_sugg
                                )

                        for i in range(0, total_sugg, 1):
                            if sel_array[i]:
                                st.session_state.p3_state1 = 1
                                break

            if st.session_state.p3_state1 == 1:
                place_db.apply_own(st.session_state.p2_state2)
                with st.container(border=True, key="추천4"):
                    st.subheader("잘 다녀오세요~")
                    st.subheader(
                        recommended["documents"][i]["place_name"],
                    )
                    st.write(
                        "url: ",
                        f"[{recommended["documents"][i]["place_url"]}]({recommended["documents"][i]["place_url"]})",
                    )
                    return_button = st.button("처음으로 돌아가기")
                if return_button:
                    st.session_state.p1_state1 = 0
                    st.session_state.p2_state1 = 0
                    st.session_state.p2_state2 = 0
                    st.session_state.p3_state1 = 0
                    st.rerun()
#-------------------------------------------------------------------검증 파트
    #api url: https://rest-api-test-self.vercel.app/api/5
    data=place_api.get_rest_api_data()
    #st.write(data)
    arr_aa=list(zip(data[0],data[1],data[2],data[3],data[4]))
    df=pd.DataFrame(
        {
            "ID": arr_aa[0],
            "TITLE": arr_aa[1],
            "PRIORITY":arr_aa[2],
            "DUE DATE":arr_aa[3],
            "ASSIGNEE":arr_aa[4]
        }
    )
    st.table(df)
#------------------------------------------------------------------검증 끝~
except Exception as e:
    st.error("오류 발생")
    print(f"error: {e}")
