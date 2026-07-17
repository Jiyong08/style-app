# -*- coding: utf-8 -*-
import os
import sys
import json
import csv
import webbrowser
import math
import unicodedata
import shutil
from kiwipiepy import Kiwi
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# 328편 소설 전체 가중 문체 평균값 상수 데이터 정의
AVERAGE_328_METRICS_BASIC = {
    "작가": "328평균",
    "작품수": 328,
    "평균문장길이_자수": 25.72310175637241,
    "문장길이편차_자수": 0.0,
    "평균문장길이_어절": 8.858846563414076,
    "평균어절길이_글자수": 2.910046906495326,
    "어휘다양도_TTR": 0.1525353428019631,
    "명사_TTR": 0.0,
    "용언_TTR": 0.0,
    "명사형종결_비율": 0.0272468144443245,
    "계사형종결_비율": 0.21059109735892567,
    "동사형종결_비율": 0.6231779030272354,
    "기타종결_비율": 0.1389841851695143,
    "명사_비율": 0.25154894408963635,
    "동사_비율": 0.11695813941809367,
    "형용사_비율": 0.015209726842228067,
    "수식언_비율": 0.05293973682584307,
    "조사_비율": 0.16388895637390147,
    "어미_비율": 0.2268468750208909,
    "일반명사_비율": 0.18241057588158843,
    "의존명사_비율": 0.02768557694549644,
    "일반동사_비율": 0.09243689394948582,
    "보조동사_비율": 0.024521245468607865,
    "일반형용사_비율": 0.015207770229782935,
    "보조형용사_비율": 0.0,
    "관형사형어미_비율": 0.05284109094840103,
    "명사형어미_비율": 0.004307808400030718,
    "주요종결어미": "다/EF, 어/EF, ᆫ다/EF"
}

AVERAGE_328_METRICS_MODERN = {
    "작가": "328평균",
    "의미흐름_유사도": 0.0,
    "개념유사도_평균": 0.0,
    "당혹도_PPL": 0.0,
    "버스트성_어절": 0.0,
    "버스트성_글자": 0.0,
    "네트워크밀도": 0.0,
    "네트워크군집도": 0.0,
    "네트워크이행성": 0.0,
    "정보엔트로피": 8.786035001257366,
    "가독성_LIX": 35.341984750625905
}

AVERAGE_328_DETAILS = {
    "basic": {
        "metadata": {
            "file_name": "weighted_average_328",
            "author": "328평균",
            "title": "328편 소설 전체 가중 평균",
            "year": "1920-2020",
            "total_works": 328
        },
        "sentence_statistics": {
            "sentence_char_stats": {
                "mean": 25.72310175637241
            }
        },
        "sentence_ending_statistics": {
            "noun_style_ratio": 0.0272468144443245,
            "copula_style_ratio": 0.21059109735892567,
            "verb_style_ratio": 0.6231779030272354,
            "other_style_ratio": 0.1389841851695143
        },
        "lexical_statistics": {
            "average_ttr": 0.1525353428019631
        },
        "pos_ratios": {
            "nouns_ratio": 0.25154894408963635,
            "verbs_ratio": 0.11695813941809367,
            "adjectives_ratio": 0.015209726842228067,
            "particles_ratio": 0.16388895637390147,
            "endings_ratio": 0.2268468750208909,
            "modifiers_ratio": 0.05293973682584307
        },
        "specialized_statistics": {
            "ending_morphemes": {
                "다/EF": 145184,
                "어/EF": 11868,
                "ᆫ다/EF": 10703,
                "어요/EF": 8185,
                "습니다/EF": 7048,
                "ᆸ니다/EF": 6647,
                "야/EF": 6024,
                "지/EF": 5284
            }
        }
    },
    "modern": {
        "의미흐름_유사도": 0.0,
        "개념유사도_평균": 0.0,
        "당혹도_PPL": 0.0,
        "버스트성_어절": 0.0,
        "버스트성_글자": 0.0,
        "네트워크밀도": 0.0,
        "네트워크군집도": 0.0,
        "네트워크이행성": 0.0,
        "정보엔트로피": 8.786035001257366,
        "가독성_LIX": 35.341984750625905
    },
    "works": [
        {
            "title": "328편 종합 평균값",
            "year": "1920-2020",
            "avg_sent_len": 25.72310175637241,
            "avg_word_len": 2.910046906495326,
            "ttr": 0.1525353428019631,
            "noun_ending": 0.0272468144443245,
            "copula_ending": 0.21059109735892567,
            "verb_ending": 0.6231779030272354,
            "nouns_ratio": 0.25154894408963635,
            "verbs_ratio": 0.11695813941809367,
            "adjectives_ratio": 0.015209726842228067,
            "particles_ratio": 0.16388895637390147,
            "endings_ratio": 0.2268468750208909,
            "nng_ratio": 0.18241057588158843,
            "nnb_ratio": 0.02768557694549644,
            "vv_ratio": 0.09243689394948582,
            "vx_verb_ratio": 0.024521245468607865,
            "va_ratio": 0.015207770229782935,
            "etm_ratio": 0.05284109094840103,
            "etn_ratio": 0.004307808400030718,
            "semantic_flow": 0.0,
            "semantic_diversity": 0.0,
            "ppl": 0.0,
            "network_density": 0.0,
            "lix": 35.341984750625905,
            "entropy": 8.786035001257366,
            "ending_morphemes": {
                "다/EF": 145184,
                "어/EF": 11868,
                "ᆫ다/EF": 10703
            }
        }
    ]
}

# CSV 안전 로드 및 디코딩 판별 함수
def load_csv_safely(file_path):
    encodings = ['utf-8-sig', 'utf-8', 'cp949', 'euc-kr']
    for enc in encodings:
        try:
            with open(file_path, 'r', encoding=enc) as f:
                content = f.read()
                reader = csv.DictReader(content.splitlines())
                rows = list(reader)
                # 헤더에 '작가'가 올바르게 존재하면 성공으로 간주
                if rows and '작가' in rows[0]:
                    return rows
        except Exception:
            continue
    # 최후 수단 (강제 디코딩)
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            reader = csv.DictReader(f)
            return list(reader)
    except Exception:
        return []

# 텍스트 내 기호 및 공백을 정제하여 순수 글자수만 남기는 함수
def clean_text_for_char_count(text):
    return "".join([c for c in text if not (
        unicodedata.category(c).startswith('P') or 
        unicodedata.category(c).startswith('Z') or 
        unicodedata.category(c).startswith('C') or
        unicodedata.category(c).startswith('S')
    )])

# 종결 방식 분류 보조 함수
def classify_vx(morph_form, prev_tag):
    if prev_tag == 'VV':
        return 'VX_verb'
    elif prev_tag == 'VA':
        return 'VX_adj'
    adj_vx_list = ['싶다', '하다', '않다', '못하다', '그렇다', '듯하다', '법하다', '성싶다', '척하다', '체하다', '직하다']
    if morph_form in adj_vx_list:
        return 'VX_adj'
    return 'VX_verb'

# 문장 종결 방식 판별 함수 (Kiwi Token 기반)
def determine_sentence_ending_type(sent_tokens):
    clean_tokens = [tok for tok in sent_tokens if not tok.tag.startswith('S')]
    if not clean_tokens:
        return "기타"
        
    # 1. 명사형 검사 (마지막 토큰)
    last_tok = clean_tokens[-1]
    noun_tags = {'NP', 'NNP', 'NNG', 'NNB', 'ETN'}
    if last_tok.tag in noun_tags:
        return "명사형"
        
    # 토큰들을 어절 단위로 재결합
    words = []
    current_word_tokens = []
    prev_end = -1
    for tok in sent_tokens:
        if prev_end != -1 and tok.start > prev_end:
            if current_word_tokens:
                words.append(current_word_tokens)
                current_word_tokens = []
        current_word_tokens.append(tok)
        prev_end = tok.start + tok.len
    if current_word_tokens:
        words.append(current_word_tokens)
        
    # 기호 제외한 어절 리스트 구축
    clean_words = []
    for w in words:
        clean_w_toks = [t for t in w if not t.tag.startswith('S')]
        if clean_w_toks:
            clean_words.append(clean_w_toks)
            
    if not clean_words:
        return "기타"
        
    # 마지막 어절의 형태소 태그 추출
    last_word_tags = [t.tag for t in clean_words[-1]]
    
    # 2. 계사형 검사 (마지막 어절에 VCP 포함)
    if 'VCP' in last_word_tags:
        return "계사형"
        
    # 3. 동사형 검사 (VV, VA, VX, VV-I, VV-R, VA-I, VA-R)
    verb_tags = {'VV', 'VA', 'VX', 'VV-I', 'VV-R', 'VA-I', 'VA-R'}
    if any(t in verb_tags for t in last_word_tags):
        return "동사형"
        
    return "기타"

# 개별 텍스트 파일 정량 계량 분석 파이프라인
def analyze_single_file(kiwi, file_path, enabled_metrics):
    try:
        # 파일 인코딩 안전 로드
        encodings = ['utf-8', 'cp949', 'utf-8-sig', 'utf-16', 'utf-16le', 'euc-kr']
        content = ""
        for enc in encodings:
            try:
                with open(file_path, 'r', encoding=enc) as f:
                    content = f.read()
                    break
            except UnicodeDecodeError:
                continue
        if not content:
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()

        sentences = kiwi.split_into_sents(content, return_tokens=True)
        sentence_count = len(sentences)
        if sentence_count == 0:
            return None

        sentence_char_lengths = []
        sentence_word_lengths = []
        word_char_lengths = []
        total_word_count = 0
        long_word_count = 0

        # 기본 텍스트 물리적 지표 계산
        for sent in sentences:
            line_text = sent.text
            cleaned_line = clean_text_for_char_count(line_text)
            sentence_char_lengths.append(len(cleaned_line))
            
            words = line_text.split()
            sentence_word_lengths.append(len(words))
            
            for w in words:
                cleaned_w = clean_text_for_char_count(w)
                if cleaned_w:
                    word_char_lengths.append(len(cleaned_w))
                    total_word_count += 1
                    if len(cleaned_w) >= 4:
                        long_word_count += 1

        # 형태소 및 품사 빈도 집계
        morpheme_frequencies = {}
        pos_class_frequencies = {
            "nouns_freq": 0, "verbs_freq": 0, "adjectives_freq": 0,
            "modifiers_freq": 0, "particles_freq": 0, "endings_freq": 0,
            "nng_freq": 0, "nnb_freq": 0, "vv_freq": 0,
            "vx_verb_freq": 0, "va_freq": 0, "vx_adj_freq": 0,
            "etm_freq": 0, "etn_freq": 0
        }
        
        unique_morphemes = set()
        total_morpheme_count = 0
        noun_tokens = 0
        noun_types = set()
        verb_adj_tokens = 0
        verb_adj_types = set()
        
        sentence_ending_counts = {
            "noun_style_count": 0, "copula_style_count": 0,
            "verb_style_count": 0, "other_style_count": 0
        }

        for sent in sentences:
            # 종결 방식 집계
            ending_type = determine_sentence_ending_type(sent.tokens)
            if ending_type == "명사형":
                sentence_ending_counts["noun_style_count"] += 1
            elif ending_type == "계사형":
                sentence_ending_counts["copula_style_count"] += 1
            elif ending_type == "동사형":
                sentence_ending_counts["verb_style_count"] += 1
            else:
                sentence_ending_counts["other_style_count"] += 1

            prev_tag = None
            for tok in sent.tokens:
                form = tok.form
                tag = tok.tag
                
                morph_key = f"{form}/{tag}"
                unique_morphemes.add(morph_key)
                morpheme_frequencies[morph_key] = morpheme_frequencies.get(morph_key, 0) + 1
                total_morpheme_count += 1
                
                if tag == 'ETM':
                    pos_class_frequencies["etm_freq"] += 1
                elif tag == 'ETN':
                    pos_class_frequencies["etn_freq"] += 1
                    
                if tag in ['NNG', 'NNP', 'NNB', 'NP', 'NR']:
                    pos_class_frequencies["nouns_freq"] += 1
                    noun_tokens += 1
                    noun_types.add(morph_key)
                    if tag == 'NNG':
                        pos_class_frequencies["nng_freq"] += 1
                    elif tag == 'NNB':
                        pos_class_frequencies["nnb_freq"] += 1
                elif tag == 'VV':
                    pos_class_frequencies["verbs_freq"] += 1
                    pos_class_frequencies["vv_freq"] += 1
                    verb_adj_tokens += 1
                    verb_adj_types.add(morph_key)
                elif tag == 'VA':
                    pos_class_frequencies["adjectives_freq"] += 1
                    pos_class_frequencies["va_freq"] += 1
                    verb_adj_tokens += 1
                    verb_adj_types.add(morph_key)
                elif tag == 'VX':
                    vx_class = classify_vx(form, prev_tag)
                    if vx_class == 'VX_verb':
                        pos_class_frequencies["verbs_freq"] += 1
                        pos_class_frequencies["vx_verb_freq"] += 1
                    else:
                        pos_class_frequencies["adjectives_freq"] += 1
                        pos_class_frequencies["vx_adj_freq"] += 1
                    verb_adj_tokens += 1
                    verb_adj_types.add(morph_key)
                elif tag in ['MM', 'MAG']:
                    pos_class_frequencies["modifiers_freq"] += 1
                elif tag.startswith('J'):
                    pos_class_frequencies["particles_freq"] += 1
                if tag.startswith('E'):
                    pos_class_frequencies["endings_freq"] += 1
                    
                prev_tag = tag

        # 결과 데이터 빌드
        result = {}
        
        # 1. 문장 구조 지표
        if enabled_metrics.get("sentence", True):
            result["avg_sent_len"] = sum(sentence_char_lengths) / sentence_count if sentence_count > 0 else 0.0
            result["avg_word_len"] = sum(word_char_lengths) / total_word_count if total_word_count > 0 else 0.0
        else:
            result["avg_sent_len"] = None
            result["avg_word_len"] = None
            
        # 2. 어휘 다양성 지표 (TTR)
        if enabled_metrics.get("lexical", True):
            result["ttr"] = len(unique_morphemes) / total_morpheme_count if total_morpheme_count > 0 else 0.0
        else:
            result["ttr"] = None
            
        # 3. 종결 방식 지표
        if enabled_metrics.get("ending", True):
            total_ending = sum(sentence_ending_counts.values())
            result["noun_ending"] = sentence_ending_counts["noun_style_count"] / total_ending if total_ending > 0 else 0.0
            result["copula_ending"] = sentence_ending_counts["copula_style_count"] / total_ending if total_ending > 0 else 0.0
            result["verb_ending"] = sentence_ending_counts["verb_style_count"] / total_ending if total_ending > 0 else 0.0
        else:
            result["noun_ending"] = None
            result["copula_ending"] = None
            result["verb_ending"] = None
            
        # 4. 품사 비율 지표
        if enabled_metrics.get("pos", True):
            def get_ratio(key):
                return pos_class_frequencies.get(key, 0) / total_morpheme_count if total_morpheme_count > 0 else 0.0
            result["nouns_ratio"] = get_ratio("nouns_freq")
            result["verbs_ratio"] = get_ratio("verbs_freq")
            result["adjectives_ratio"] = get_ratio("adjectives_freq")
            result["particles_ratio"] = get_ratio("particles_freq")
            result["endings_ratio"] = get_ratio("endings_freq")
            result["nng_ratio"] = get_ratio("nng_freq")
            result["nnb_ratio"] = get_ratio("nnb_freq")
            result["vv_ratio"] = get_ratio("vv_freq")
            result["vx_verb_ratio"] = get_ratio("vx_verb_freq")
            result["va_ratio"] = get_ratio("va_freq")
            result["etm_ratio"] = get_ratio("etm_freq")
            result["etn_ratio"] = get_ratio("etn_freq")
        else:
            for k in ["nouns_ratio", "verbs_ratio", "adjectives_ratio", "particles_ratio", "endings_ratio", "nng_ratio", "nnb_ratio", "vv_ratio", "vx_verb_ratio", "va_ratio", "etm_ratio", "etn_ratio"]:
                result[k] = None
                
        # 5. 가독성 및 엔트로피 지표
        if enabled_metrics.get("readability", True):
            average_sentence_length_words = total_word_count / sentence_count if sentence_count > 0 else 0.0
            long_word_ratio = (long_word_count * 100) / total_word_count if total_word_count > 0 else 0.0
            lix_score = average_sentence_length_words + long_word_ratio
            
            entropy = 0.0
            for count in morpheme_frequencies.values():
                prob = count / total_morpheme_count
                entropy -= prob * math.log2(prob)
                
            result["lix"] = lix_score
            result["entropy"] = entropy
        else:
            result["lix"] = None
            result["entropy"] = None
            
        ending_morphs = {}
        for morph_key, freq in morpheme_frequencies.items():
            if '/' in morph_key:
                form, tag = morph_key.rsplit('/', 1)
                if tag == 'EF':
                    ending_morphs[form] = freq
        result["ending_morphemes"] = ending_morphs
            
        result["title"] = os.path.basename(file_path).replace('.txt', '')
        result["year"] = ""
        
        return result
    except Exception as e:
        print(f"파일 분석 중 예외 발생: {e}")
        raise RuntimeError(f"파일 '{os.path.basename(file_path)}' 분석 중 오류가 발생했습니다: {e}")

# 나만의 분석 그룹 데이터 병합
def merge_analysis_results(works_results, author_name="미상"):
    n = len(works_results)
    if n == 0:
        return None, None
        
    merged = {
        "작가": author_name,
        "작품수": n
    }
    
    metrics_keys = [
        "avg_sent_len", "avg_word_len", "ttr", "noun_ending", "copula_ending", "verb_ending",
        "nouns_ratio", "verbs_ratio", "adjectives_ratio", "particles_ratio", "endings_ratio",
        "nng_ratio", "nnb_ratio", "vv_ratio", "vx_verb_ratio", "va_ratio", "etm_ratio", "etn_ratio",
        "lix", "entropy"
    ]
    
    for key in metrics_keys:
        valid_vals = [w[key] for w in works_results if w[key] is not None]
        if valid_vals:
            merged[key] = sum(valid_vals) / len(valid_vals)
        else:
            merged[key] = None
            
    basic_record = {
        "작가": author_name,
        "작품수": n,
        "평균문장길이_자수": merged["avg_sent_len"],
        "평균어절길이_글자수": merged["avg_word_len"],
        "어휘다양도_TTR": merged["ttr"],
        "명사형종결_비율": merged["noun_ending"],
        "계사형종결_비율": merged["copula_ending"],
        "동사형종결_비율": merged["verb_ending"],
        
        "명사_비율": merged["nouns_ratio"],
        "동사_비율": merged["verbs_ratio"],
        "형용사_비율": merged["adjectives_ratio"],
        "조사_비율": merged["particles_ratio"],
        "어미_비율": merged["endings_ratio"],
        "일반명사_비율": merged["nng_ratio"],
        "의존명사_비율": merged["nnb_ratio"],
        "일반동사_비율": merged["vv_ratio"],
        "보조동사_비율": merged["vx_verb_freq"] if "vx_verb_freq" in merged else merged.get("vx_verb_ratio"),
        "일반형용사_비율": merged["va_ratio"],
        "관형사형어미_비율": merged["etm_ratio"],
        "명사형어미_비율": merged["etn_ratio"]
    }
    # 보조동사 매핑 예외 방어코드
    if basic_record["보조동사_비율"] is None:
        basic_record["보조동사_비율"] = merged["vx_verb_ratio"]
    
    modern_record = {
        "작가": author_name,
        "의미흐름_유사도": None,
        "개념유사도_평균": None,
        "당혹도_PPL": None,
        "버스트성_어절": None,
        "버스트성_글자": None,
        "네트워크밀도": None,
        "가독성_LIX": merged["lix"],
        "정보엔트로피": merged["entropy"]
    }
    
    return basic_record, modern_record

class SDGsStyleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SDGs 문체 분석기 v0.5")
        self.root.geometry("1575x850")
        self.root.resizable(True, True)
        
        # 다크 테마 컬러 정의
        self.bg_dark = "#1e1e2e"
        self.bg_panel = "#313244"
        self.fg_white = "#cdd6f4"
        self.accent_blue = "#89b4fa"
        self.accent_green = "#a6e3a1"
        self.accent_red = "#f38ba8"
        
        self.root.configure(bg=self.bg_dark)
        self.base_dir = r"C:\SDGs-style"
        self.file_paths = []
        self.file_metadata = {}  # 파일 경로 -> {author, title, year, group}
        self.loaded_past_results = []  # 과거 불러온 분석 결과 목록
        
        self.setup_ui()
        self.check_environment()
        
    def setup_ui(self):
        # 상단 타이틀
        title_label = tk.Label(self.root, text="✒️ SDGs 문체 분석기 v0.5", 
                               font=("Noto Sans KR", 16, "bold"), fg=self.accent_blue, bg=self.bg_dark)
        title_label.pack(pady=(15, 10))
        
        # 메인 좌우 분할 컨테이너 프레임
        main_container = tk.Frame(self.root, bg=self.bg_dark)
        main_container.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # 좌측 열 (파일 관리 및 트리뷰)
        left_panel = tk.Frame(main_container, bg=self.bg_dark, width=710)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # 우측 열 (설정 및 실행 제어)
        right_panel = tk.Frame(main_container, bg=self.bg_dark, width=570)
        right_panel.pack(side="right", fill="both", padx=(10, 0))
        right_panel.pack_propagate(False)
        
        # 1. 파일 선택 및 목록 패널 (좌측 패널에 부착)
        file_frame = tk.LabelFrame(left_panel, text=" 1. 분석 대상 파일 및 메타정보 설정 ", 
                                   font=("Noto Sans KR", 10, "bold"), fg=self.fg_white, bg=self.bg_panel, bd=1, relief="solid")
        file_frame.pack(fill="both", expand=True)
        
        # 좌측 내부: 트리뷰 (표)
        left_sub = tk.Frame(file_frame, bg=self.bg_panel)
        left_sub.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        
        cols = ("file_name", "author", "title", "year")
        self.tree = ttk.Treeview(left_sub, columns=cols, show="headings", height=22)
        self.tree.heading("file_name", text="파일명")
        self.tree.heading("author", text="작가명")
        self.tree.heading("title", text="작품명")
        self.tree.heading("year", text="연도")
        
        self.tree.column("file_name", width=310, anchor="w")
        self.tree.column("author", width=85, anchor="center")
        self.tree.column("title", width=130, anchor="w")
        self.tree.column("year", width=60, anchor="center")
        
        # 스크롤바 장착
        scrollbar = ttk.Scrollbar(left_sub, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 트리뷰 선택 이벤트 바인딩
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        
        # 우측 내부: 개별 메타데이터 수정 패널
        right_sub = tk.Frame(file_frame, bg=self.bg_panel)
        right_sub.pack(side="right", fill="y", padx=10, pady=10)
        
        # 파일 추가/삭제 단축 버튼
        btn_layout = tk.Frame(right_sub, bg=self.bg_panel)
        btn_layout.pack(fill="x", pady=(0, 5))
        
        add_btn = tk.Button(btn_layout, text="파일 추가", command=self.add_files, 
                            bg=self.accent_blue, fg="#11111b", font=("Noto Sans KR", 9, "bold"), width=11, bd=0, activebackground="#74c7ec")
        add_btn.pack(side="left", padx=2)
        
        del_btn = tk.Button(btn_layout, text="선택 삭제", command=self.delete_files, 
                            bg=self.accent_red, fg="#11111b", font=("Noto Sans KR", 9, "bold"), width=11, bd=0, activebackground="#fda1a1")
        del_btn.pack(side="right", padx=2)
        
        # 메타정보 개별 수정 필드들
        tk.Label(right_sub, text="[선택된 파일 정보 편집]", font=("Noto Sans KR", 9, "bold"), fg=self.accent_blue, bg=self.bg_panel).pack(anchor="w", pady=(5, 5))
        
        edit_grid = tk.Frame(right_sub, bg=self.bg_panel)
        edit_grid.pack(fill="x")
        
        # 작가명
        tk.Label(edit_grid, text="작가명:", font=("Noto Sans KR", 9), fg=self.fg_white, bg=self.bg_panel).grid(row=0, column=0, sticky="w", pady=2)
        self.edit_author = tk.Entry(edit_grid, bg="#181825", fg=self.fg_white, font=("Noto Sans KR", 9), width=15, bd=1, relief="solid")
        self.edit_author.grid(row=0, column=1, sticky="w", padx=5, pady=2)
        
        # 작품명
        tk.Label(edit_grid, text="작품명:", font=("Noto Sans KR", 9), fg=self.fg_white, bg=self.bg_panel).grid(row=1, column=0, sticky="w", pady=2)
        self.edit_title = tk.Entry(edit_grid, bg="#181825", fg=self.fg_white, font=("Noto Sans KR", 9), width=15, bd=1, relief="solid")
        self.edit_title.grid(row=1, column=1, sticky="w", padx=5, pady=2)
        
        # 연도
        tk.Label(edit_grid, text="연 도:", font=("Noto Sans KR", 9), fg=self.fg_white, bg=self.bg_panel).grid(row=2, column=0, sticky="w", pady=2)
        self.edit_year = tk.Entry(edit_grid, bg="#181825", fg=self.fg_white, font=("Noto Sans KR", 9), width=15, bd=1, relief="solid")
        self.edit_year.grid(row=2, column=1, sticky="w", padx=5, pady=2)
        
        # 그룹 설정 제거됨
        
        # 적용 버튼
        apply_btn = tk.Button(right_sub, text="선택 항목 정보 적용", command=self.apply_metadata_changes, 
                              bg=self.accent_green, fg="#11111b", font=("Noto Sans KR", 9, "bold"), height=1, bd=0, activebackground="#a6e3a1")
        apply_btn.pack(fill="x", pady=(10, 0))
        
        # 2. 사용자 사전 설정 패널 (우측 패널에 부착)
        dict_frame = tk.LabelFrame(right_panel, text=" 2. 사용자 사전 정의 (형태소 분석 전 고유명사 추가) ", 
                                   font=("Noto Sans KR", 10, "bold"), fg=self.fg_white, bg=self.bg_panel, bd=1, relief="solid")
        dict_frame.pack(fill="x", pady=(0, 10))
        
        dict_label = tk.Label(dict_frame, text="사용자 사전에 등록할 고유명사를 쉼표(,)로 구분하여 입력하세요:", 
                              font=("Noto Sans KR", 9), fg=self.fg_white, bg=self.bg_panel)
        dict_label.pack(anchor="w", padx=10, pady=(5, 0))
        
        self.dict_entry = tk.Entry(dict_frame, bg="#181825", fg=self.fg_white, insertbackground=self.fg_white, 
                                   font=("Noto Sans KR", 9), bd=1, relief="solid")
        self.dict_entry.pack(fill="x", padx=10, pady=(0, 10))
        self.dict_entry.insert(0, "예: 홍길동, 한양대학교, SDGs")
        self.dict_entry.bind("<FocusIn>", self.clear_placeholder)
        
        # 3. 작가명 입력 패널 (우측 패널에 부착)
        author_frame = tk.LabelFrame(right_panel, text=" 3. 결과에 표시할 그룹명 정의 ", 
                                     font=("Noto Sans KR", 10, "bold"), fg=self.fg_white, bg=self.bg_panel, bd=1, relief="solid")
        author_frame.pack(fill="x", pady=(0, 10))
        
        # 작가명(그룹명) 정의 활성화 체크박스 추가
        self.use_group_var = tk.BooleanVar(value=False)
        self.use_group_check = tk.Checkbutton(author_frame, text="그룹명 일괄 지정 및 그룹 분석 활성화", 
                                              variable=self.use_group_var, bg=self.bg_panel, fg=self.fg_white, 
                                              selectcolor=self.bg_dark, font=("Noto Sans KR", 9), 
                                              activebackground=self.bg_panel, activeforeground=self.fg_white,
                                              command=self.toggle_author_entry)
        self.use_group_check.pack(anchor="w", padx=10, pady=(5, 2))
        
        author_label = tk.Label(author_frame, text="작가명(그룹명)을 입력하세요 (비워둘 시 '미상'으로 처리):", 
                                 font=("Noto Sans KR", 9), fg=self.fg_white, bg=self.bg_panel)
        author_label.pack(anchor="w", padx=10, pady=(5, 0))
        
        self.author_entry = tk.Entry(author_frame, bg="#181825", fg=self.fg_white, insertbackground=self.fg_white, 
                                     font=("Noto Sans KR", 9), bd=1, relief="solid")
        self.author_entry.pack(fill="x", padx=10, pady=(0, 10))
        self.author_entry.insert(0, "나의 분석 그룹")
        self.author_entry.config(state="disabled") # 기본 비활성화
        
        # 기존 작가 비교 포함 체크박스
        self.include_samples_var = tk.BooleanVar(value=False)
        self.samples_check = tk.Checkbutton(author_frame, text="기존 56인 근현대 작가 문체 데이터(샘플)를 대시보드에 함께 로드하여 비교", 
                                            variable=self.include_samples_var, bg=self.bg_panel, fg=self.fg_white, 
                                            selectcolor=self.bg_dark, font=("Noto Sans KR", 9), 
                                            activebackground=self.bg_panel, activeforeground=self.fg_white)
        self.samples_check.pack(anchor="w", padx=10, pady=(0, 5))
        
        # 328편 평균 비교군 포함 체크박스
        self.include_average_328_var = tk.BooleanVar(value=True)
        self.average_328_check = tk.Checkbutton(author_frame, text="기존 328편 전체 종합 문체 평균값('328평균') 비교군 포함", 
                                                variable=self.include_average_328_var, bg=self.bg_panel, fg=self.fg_white, 
                                                selectcolor=self.bg_dark, font=("Noto Sans KR", 9), 
                                                activebackground=self.bg_panel, activeforeground=self.fg_white)
        self.average_328_check.pack(anchor="w", padx=10, pady=(0, 10))
        
        # 💾 과거 분석 결과(비교군) 불러오기 프레임
        past_frame = tk.LabelFrame(author_frame, text=" 💾 과거 분석 결과(비교군) 연동 ", 
                                   font=("Noto Sans KR", 9, "bold"), fg=self.accent_blue, bg=self.bg_panel, bd=1, relief="solid")
        past_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        past_btn_layout = tk.Frame(past_frame, bg=self.bg_panel)
        past_btn_layout.pack(fill="x", padx=5, pady=5)
        
        load_past_btn = tk.Button(past_btn_layout, text="과거 결과 가져오기", command=self.load_past_result_files, 
                                  bg=self.accent_blue, fg="#11111b", font=("Noto Sans KR", 8, "bold"), width=16, bd=0, activebackground="#74c7ec")
        load_past_btn.pack(side="left", padx=2)
        
        remove_past_btn = tk.Button(past_btn_layout, text="선택 항목 제외", command=self.remove_past_result_item, 
                                    bg=self.accent_red, fg="#11111b", font=("Noto Sans KR", 8, "bold"), width=14, bd=0, activebackground="#fda1a1")
        remove_past_btn.pack(side="right", padx=2)
        
        self.past_listbox = tk.Listbox(past_frame, bg="#181825", fg=self.fg_white, font=("Noto Sans KR", 8), height=3, bd=0, selectbackground=self.accent_blue)
        self.past_listbox.pack(fill="x", padx=5, pady=(0, 5))
        
        # 4. 분석 지표 선택 패널 (우측 패널에 부착)
        metrics_frame = tk.LabelFrame(right_panel, text=" 4. 분석 항목 선택 ", 
                                      font=("Noto Sans KR", 10, "bold"), fg=self.fg_white, bg=self.bg_panel, bd=1, relief="solid")
        metrics_frame.pack(fill="x", pady=(0, 10))
        
        self.metric_vars = {
            "sentence": tk.BooleanVar(value=True),
            "lexical": tk.BooleanVar(value=True),
            "ending": tk.BooleanVar(value=True),
            "pos": tk.BooleanVar(value=True),
            "readability": tk.BooleanVar(value=True)
        }
        
        check_container = tk.Frame(metrics_frame, bg=self.bg_panel)
        check_container.pack(pady=10, padx=10)
        
        tk.Checkbutton(check_container, text="문장 구조 (길이)", variable=self.metric_vars["sentence"], 
                       bg=self.bg_panel, fg=self.fg_white, selectcolor=self.bg_dark, font=("Noto Sans KR", 9), activebackground=self.bg_panel, activeforeground=self.fg_white).grid(row=0, column=0, padx=10, sticky="w")
        tk.Checkbutton(check_container, text="어휘 다양성 (TTR)", variable=self.metric_vars["lexical"], 
                       bg=self.bg_panel, fg=self.fg_white, selectcolor=self.bg_dark, font=("Noto Sans KR", 9), activebackground=self.bg_panel, activeforeground=self.fg_white).grid(row=0, column=1, padx=10, sticky="w")
        tk.Checkbutton(check_container, text="문장 종결 방식", variable=self.metric_vars["ending"], 
                       bg=self.bg_panel, fg=self.fg_white, selectcolor=self.bg_dark, font=("Noto Sans KR", 9), activebackground=self.bg_panel, activeforeground=self.fg_white).grid(row=0, column=2, padx=10, sticky="w")
        tk.Checkbutton(check_container, text="품사(POS) 비율", variable=self.metric_vars["pos"], 
                       bg=self.bg_panel, fg=self.fg_white, selectcolor=self.bg_dark, font=("Noto Sans KR", 9), activebackground=self.bg_panel, activeforeground=self.fg_white).grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Checkbutton(check_container, text="가독성 (LIX) & 엔트로피", variable=self.metric_vars["readability"], 
                       bg=self.bg_panel, fg=self.fg_white, selectcolor=self.bg_dark, font=("Noto Sans KR", 9), activebackground=self.bg_panel, activeforeground=self.fg_white).grid(row=1, column=1, padx=10, pady=5, sticky="w")
        
        # 5. 분석 실행 및 대시보드 오픈 버튼 (우측 패널에 부착)
        run_btn = tk.Button(right_panel, text="🚀 문체 분석 실행 및 대시보드 열기", command=self.run_analysis, 
                            bg=self.accent_green, fg="#11111b", font=("Noto Sans KR", 12, "bold"), bd=0, height=2, activebackground="#a6e3a1")
        run_btn.pack(fill="x", pady=(10, 0))

    def check_environment(self):
        # C:\SDGs-style 폴더 상태 점검
        if not os.path.exists(self.base_dir):
            try:
                os.makedirs(self.base_dir)
                os.makedirs(os.path.join(self.base_dir, "publish"))
                os.makedirs(os.path.join(self.base_dir, "user_data"))
                messagebox.showinfo("안내", f"{self.base_dir} 폴더가 자동으로 생성되었습니다. 대시보드 템플릿(publish 폴더 등)과 작가 비교 데이터 파일들을 {self.base_dir}에 복사해 주세요.")
            except Exception as e:
                messagebox.showerror("오류", f"설치 경로 생성 실패: {e}")
                
    def load_past_result_files(self):
        user_data_dir = os.path.join(self.base_dir, "user_data")
        os.makedirs(user_data_dir, exist_ok=True)
        
        files = filedialog.askopenfilenames(
            title="과거 분석 결과 파일(.json) 선택",
            initialdir=user_data_dir,
            filetypes=[("JSON files", "*.json")]
        )
        
        if not files:
            return
            
        for filepath in files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # 유효성 검사 (과거 저장 포맷 맞는지 체크)
                if not all(k in data for k in ["author", "basic_record", "modern_record"]):
                    messagebox.showerror("오류", f"올바르지 않은 분석 결과 파일입니다:\n{os.path.basename(filepath)}")
                    continue
                
                author_name = data["author"]
                
                # 중복 등록 방어
                if any(x["author"] == author_name for x in self.loaded_past_results):
                    messagebox.showwarning("주의", f"이미 동일한 이름의 과거 결과가 등록되어 있습니다: {author_name}")
                    continue
                
                # 등록 추가
                self.loaded_past_results.append({
                    "path": filepath,
                    "author": author_name,
                    "data": data
                })
                self.past_listbox.insert(tk.END, f"📜 {author_name} ({os.path.basename(filepath)})")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 불러오는데 실패했습니다: {e}")

    def remove_past_result_item(self):
        selected_indices = self.past_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("주의", "제외할 과거 결과 항목을 리스트박스에서 선택해 주세요.")
            return
            
        for idx in reversed(selected_indices):
            self.past_listbox.delete(idx)
            del self.loaded_past_results[idx]
                
    def clear_placeholder(self, event):
        if self.dict_entry.get().startswith("예:"):
            self.dict_entry.delete(0, tk.END)
            
    def add_files(self):
        files = filedialog.askopenfilenames(title="소설 텍스트 파일 추가", filetypes=[("Text files", "*.txt")])
        default_author = self.author_entry.get().strip()
        if not default_author:
            default_author = "미상"
            
        for f in files:
            if f not in self.file_paths:
                self.file_paths.append(f)
                file_name = os.path.basename(f)
                title = os.path.splitext(file_name)[0]
                year = "미상"
                group = "그룹 A"
                
                # 메타데이터 생성
                self.file_metadata[f] = {
                    "author": default_author,
                    "title": title,
                    "year": year,
                    "group": group
                }
                
                # 트리뷰 삽입
                self.tree.insert("", "end", iid=f, values=(file_name, default_author, title, year))
                
    def delete_files(self):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showwarning("경고", "삭제할 파일을 목록에서 선택하세요.")
            return
            
        for item in selected_items:
            # item 자체가 파일 경로(iid)임
            if item in self.file_paths:
                self.file_paths.remove(item)
            if item in self.file_metadata:
                del self.file_metadata[item]
            self.tree.delete(item)
            
    def on_tree_select(self, event):
        sel = self.tree.selection()
        if sel:
            path = sel[0]
            meta = self.file_metadata.get(path, {})
            self.edit_author.delete(0, tk.END)
            self.edit_author.insert(0, meta.get("author", "미상"))
            self.edit_title.delete(0, tk.END)
            self.edit_title.insert(0, meta.get("title", ""))
            self.edit_year.delete(0, tk.END)
            self.edit_year.insert(0, meta.get("year", "미상"))
            
    def apply_metadata_changes(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("경고", "정보를 변경할 파일을 목록에서 먼저 선택해 주세요.")
            return
            
        author = self.edit_author.get().strip() or "미상"
        title = self.edit_title.get().strip() or "미상"
        year = self.edit_year.get().strip() or "미상"
        group = "그룹 A"
        
        for path in sel:
            self.file_metadata[path] = {
                "author": author,
                "title": title,
                "year": year,
                "group": group
            }
            self.tree.item(path, values=(os.path.basename(path), author, title, year))
        messagebox.showinfo("성공", "선택한 작품의 메타정보가 성공적으로 변경되었습니다.")
        
    def toggle_author_entry(self):
        if self.use_group_var.get():
            self.author_entry.config(state="normal")
        else:
            self.author_entry.config(state="disabled")
            
    def run_analysis(self):
        try:
            self._run_analysis_impl()
        except Exception as e:
            messagebox.showerror("오류", f"분석 실행 중 실패가 발생했습니다:\n{e}")

    def _run_analysis_impl(self):
        if not self.file_paths and not self.loaded_past_results:
            messagebox.showwarning("경고", "분석할 파일이나 비교할 과거 분석 결과가 선택되지 않았습니다. 파일 추가 혹은 과거 결과 가져오기를 수행해 주세요.")
            return
            
        # 결과에 표시할 작가명 조회
        user_author_name = self.author_entry.get().strip()
        if not user_author_name:
            user_author_name = "미상"
            
        enabled_metrics = {k: v.get() for k, v in self.metric_vars.items()}
        
        # 1. Kiwi 사전 구축
        kiwi = Kiwi()
        user_words_raw = self.dict_entry.get().strip()
        if user_words_raw and not user_words_raw.startswith("예:"):
            words_list = [w.strip() for w in user_words_raw.split(',') if w.strip()]
            for word in words_list:
                kiwi.add_user_word(word, 'NNP')
                
        # 2. 파일별 분석 수행
        works_results = []
        for path in self.file_paths:
            res = analyze_single_file(kiwi, path, enabled_metrics)
            if res:
                meta = self.file_metadata.get(path, {})
                w_author = meta.get("author") or "미상"
                w_title = meta.get("title") or "미상"
                w_year = meta.get("year") or "미상"
                w_group = meta.get("group") or "그룹 A"
                
                # data.js 구조에 맞추기 위해 key 필드들 매핑
                works_results.append({
                    "path": path,
                    "title": w_title,
                    "author": w_author,
                    "year": w_year,
                    "group": w_group,
                    "avg_sent_len": res["avg_sent_len"],
                    "avg_word_len": res["avg_word_len"],
                    "ttr": res["ttr"],
                    "lix": res["lix"],
                    "entropy": res["entropy"],
                    "ppl": 0.0, # 로컬 계산 제외
                    "ending_morphemes": res.get("ending_morphemes", {}),
                    "noun_ending": res["noun_ending"],
                    "copula_ending": res["copula_ending"],
                    "verb_ending": res["verb_ending"],
                    
                    "nouns_ratio": res["nouns_ratio"],
                    "verbs_ratio": res["verbs_ratio"],
                    "adjectives_ratio": res["adjectives_ratio"],
                    "particles_ratio": res["particles_ratio"],
                    "endings_ratio": res["endings_ratio"],
                    "nng_ratio": res["nng_ratio"],
                    "nnb_ratio": res["nnb_ratio"],
                    "vv_ratio": res["vv_ratio"],
                    "vx_verb_ratio": res["vx_verb_ratio"],
                    "va_ratio": res["va_ratio"],
                    "etm_ratio": res["etm_ratio"],
                    "etn_ratio": res["etn_ratio"],
                    
                    "semantic_flow": 0.0,
                    "semantic_diversity": 0.0,
                    "network_density": 0.0
                })
                
        if not works_results and not self.loaded_past_results:
            messagebox.showerror("오류", "분석이 성공적으로 완료된 파일이 없으며, 비교할 과거 분석 결과도 존재하지 않습니다.")
            return
            
        # 3. 그룹별 병합 및 개별 작품 비교 데이터 생성
        virtual_authors = []
        
        if works_results:
            if self.use_group_var.get():
                group_a_works = [w for w in works_results if w["group"] == "그룹 A"]
                group_b_works = [w for w in works_results if w["group"] == "그룹 B"]
                
                # 3-1. 그룹 A 병합 레코드 생성 (기존 user_author_name 역할을 대체 혹은 그룹화)
                if group_a_works:
                    g_a_name = f"그룹 A ({user_author_name})" if len(group_b_works) > 0 else user_author_name
                    basic_a, modern_a = merge_analysis_results(group_a_works, g_a_name)
                    virtual_authors.append((basic_a, modern_a, group_a_works))
                    
                # 3-2. 그룹 B 병합 레코드 생성 (그룹 대 그룹 비교 활성화 시)
                if group_b_works:
                    g_b_name = "그룹 B (비교군)"
                    basic_b, modern_b = merge_analysis_results(group_b_works, g_b_name)
                    virtual_authors.append((basic_b, modern_b, group_b_works))
                    
                # 3-3. 개별 작품별 비교 레코드 생성 (작품별 세분화)
                for w in works_results:
                    work_virtual_name = f"작품: {w['author']} - {w['title']}"
                    basic_w, modern_w = merge_analysis_results([w], work_virtual_name)
                    virtual_authors.append((basic_w, modern_w, [w]))
            else:
                # 일괄 그룹 지정 체크박스를 선택하지 않았을 때 (기본값)
                # 작가명이 '미상'인 경우에는 연번 처리하고, 동일 작가명은 평균치를 등록
                misang_counter = 1
                for w in works_results:
                    author_stripped = w["author"].strip()
                    if not author_stripped or author_stripped == "미상":
                        w["author"] = f"미상{misang_counter}"
                        misang_counter += 1
                
                author_groups = {}
                for w in works_results:
                    auth = w["author"]
                    if auth not in author_groups:
                        author_groups[auth] = []
                    author_groups[auth].append(w)
                
                for auth, w_list in author_groups.items():
                    basic_w, modern_w = merge_analysis_results(w_list, auth)
                    virtual_authors.append((basic_w, modern_w, w_list))
            
        # 기존 작가 비교 포함 선택 여부
        include_samples = self.include_samples_var.get()
        
        # 4. 기존 작가 정보 로드 및 병합
        csv_basic_path = os.path.join(self.base_dir, "authors_comparison.csv")
        csv_modern_path = os.path.join(self.base_dir, "modern_authors_comparison.csv")
        
        basic_metrics = []
        if include_samples and os.path.exists(csv_basic_path):
            rows = load_csv_safely(csv_basic_path)
            for row in rows:
                # 가상 작가명과 이름이 동일한 경우 덮어쓰기 위해 스킵
                if any(row.get("작가") == va[0]["작가"] for va in virtual_authors):
                    continue
                item = {"작가": row.get("작가"), "작품수": int(row.get("작품수", 0))}
                for k, v in row.items():
                    if k not in ["작가", "작품수"]:
                        item[k] = float(v) if v else 0.0
                basic_metrics.append(item)
                    
        # 328편 평균 비교군 데이터셋 주입
        if self.include_average_328_var.get():
            basic_metrics.append(AVERAGE_328_METRICS_BASIC)
            
        # 가상 작가(그룹 및 개별 작품) 데이터 추가
        for va in virtual_authors:
            basic_metrics.append(va[0])
        
        modern_metrics = []
        if include_samples and os.path.exists(csv_modern_path):
            rows = load_csv_safely(csv_modern_path)
            for row in rows:
                if any(row.get("작가") == va[1]["작가"] for va in virtual_authors):
                    continue
                item = {"작가": row.get("작가")}
                for k, v in row.items():
                    if k != "작가":
                        item[k] = float(v) if v else 0.0
                modern_metrics.append(item)
                
        if self.include_average_328_var.get():
            modern_metrics.append(AVERAGE_328_METRICS_MODERN)
                    
        for va in virtual_authors:
            modern_metrics.append(va[1])
        
        # 5. 작가 세부 프로파일 로드
        author_details = {}
        basic_profiles_dir = os.path.join(self.base_dir, "author_profiles")
        modern_profiles_dir = os.path.join(self.base_dir, "modern_author_profiles")
        
        # 기존 프로파일 JSON 파일들 스캔하여 details 채우기
        if include_samples and os.path.exists(basic_profiles_dir):
            for filename in os.listdir(basic_profiles_dir):
                if filename.endswith('_profile.json'):
                    author_name = filename.replace('_profile.json', '')
                    if author_name == "단편인저자":
                        continue
                        
                    path = os.path.join(basic_profiles_dir, filename)
                    try:
                        with open(path, 'r', encoding='utf-8') as file:
                            data = json.load(file)
                            
                        # 기존 작품 정보 수집은 data.js에 이미 빌드되어 있었으나,
                        # 로컬 백엔드 연동을 위해 details의 works를 갱신
                        author_details[author_name] = {
                            "basic": {
                                "metadata": data.get("metadata", {}),
                                "sentence_statistics": data.get("sentence_statistics", {}),
                                "sentence_ending_statistics": data.get("sentence_ending_statistics", {}),
                                "lexical_statistics": data.get("lexical_statistics", {}),
                                "pos_ratios": data.get("pos_ratios", {}),
                                "specialized_statistics": data.get("specialized_statistics", {})
                            },
                            "modern": {},
                            "works": []
                        }
                    except Exception as e:
                        print(f"기초 프로파일 로드 에러: {e}")
                        
        if include_samples and os.path.exists(modern_profiles_dir):
            for filename in os.listdir(modern_profiles_dir):
                if filename.endswith('_modern_profile.json'):
                    author_name = filename.replace('_modern_profile.json', '')
                    if author_name == "단편인저자":
                        continue
                        
                    path = os.path.join(modern_profiles_dir, filename)
                    try:
                        with open(path, 'r', encoding='utf-8') as file:
                            data = json.load(file)
                            
                        if author_name not in author_details:
                            author_details[author_name] = {"basic": {}, "modern": {}, "works": []}
                        author_details[author_name]["modern"] = {
                            "의미흐름_유사도": data.get("의미흐름_유사도", 0),
                            "개념유사도_평균": data.get("개념유사도_평균", 0),
                            "당혹도_PPL": data.get("당혹도_PPL", 0),
                            "버스트성_어절": data.get("버스트성_어절", 0),
                            "버스트성_글자": data.get("버스트성_글자", 0),
                            "네트워크밀도": data.get("네트워크밀도", 0),
                            "네트워크군집도": data.get("네트워크군집도", 0),
                            "네트워크이행성": data.get("네트워크이행성", 0),
                            "정보엔트로피": data.get("정보엔트로피", 0),
                            "가독성_LIX": data.get("가독성_LIX", 0)
                        }
                    except Exception as e:
                        print(f"현대적 프로파일 로드 에러: {e}")
                        
        # 기존 작품 데이터가 있는 data.js를 파싱하거나, 백업하여 복구할 수 없는 경우를 대비하여
        # 기존 data.js를 한 번 메모리에 복구하려고 시도
        data_js_path = os.path.join(self.base_dir, "publish", "data.js")
        
        if include_samples and os.path.exists(data_js_path):
            try:
                with open(data_js_path, 'r', encoding='utf-8') as f:
                    js_data = f.read()
                if "const AUTHOR_DETAILS =" in js_data:
                    start_idx = js_data.find("const AUTHOR_DETAILS =") + len("const AUTHOR_DETAILS =")
                    # data.js 구조의 마지막에 위치하므로 rfind 사용
                    end_idx = js_data.rfind(";")
                    details_str = js_data[start_idx:end_idx].strip()
                    temp_details = json.loads(details_str)
                    
                    for auth, val in temp_details.items():
                        if any(auth == va[0]["작가"] for va in virtual_authors):
                            continue
                        if auth in author_details:
                            author_details[auth]["works"] = val.get("works", [])
            except Exception as e:
                print(f"기존 data.js에서 작품 복원 시 에러: {e}")
                
        if self.include_average_328_var.get():
            author_details["328평균"] = AVERAGE_328_DETAILS
                
        # 가상 작가(그룹 및 개별 작품) 데이터 details 주입
        for va in virtual_authors:
            basic_rec = va[0]
            modern_rec = va[1]
            works_list = va[2]
            v_name = basic_rec["작가"]
            
            # 어미 빈도 계산 및 정렬
            merged_endings = {}
            for w in works_list:
                w_endings = w.get("ending_morphemes", {})
                for morph, freq in w_endings.items():
                    merged_endings[morph] = merged_endings.get(morph, 0) + freq
            sorted_endings = dict(sorted(merged_endings.items(), key=lambda x: x[1], reverse=True)[:8])
            
            author_details[v_name] = {
                "basic": {
                    "metadata": {
                        "file_name": "user_group", 
                        "author": v_name, 
                        "title": "분석 그룹", 
                        "year": "2026",
                        "total_works": len(works_list)
                    },
                    "sentence_statistics": {
                        "sentence_char_stats": {
                            "mean": basic_rec["평균문장길이_자수"] or 0.0
                        }
                    },
                    "sentence_ending_statistics": {
                        "noun_style_ratio": basic_rec["명사형종결_비율"] or 0.0,
                        "copula_style_ratio": basic_rec["계사형종결_비율"] or 0.0,
                        "verb_style_ratio": basic_rec["동사형종결_비율"] or 0.0,
                        "other_style_ratio": 0.0
                    },
                    "lexical_statistics": {
                        "average_ttr": basic_rec["어휘다양도_TTR"] or 0.0
                    },
                    "pos_ratios": {
                        "nouns_ratio": basic_rec["명사_비율"] or 0.0,
                        "verbs_ratio": basic_rec["동사_비율"] or 0.0,
                        "adjectives_ratio": basic_rec["형용사_비율"] or 0.0,
                        "particles_ratio": basic_rec["조사_비율"] or 0.0,
                        "endings_ratio": basic_rec["어미_비율"] or 0.0,
                        "modifiers_ratio": 0.0
                    },
                    "specialized_statistics": {
                        "ending_morphemes": sorted_endings
                    }
                },
                "modern": {
                    "의미흐름_유사도": 0.0,
                    "개념유사도_평균": 0.0,
                    "당혹도_PPL": 0.0,
                    "버스트성_어절": 0.0,
                    "버스트성_글자": 0.0,
                    "네트워크밀도": 0.0,
                    "네트워크군집도": 0.0,
                    "네트워크이행성": 0.0,
                    "정보엔트로피": modern_rec["정보엔트로피"] or 0.0,
                    "가독성_LIX": modern_rec["가독성_LIX"] or 0.0
                },
                "works": works_list
            }
            
            # 신규 분석 완료된 그룹/작가 정보를 user_data 폴더에 자동으로 JSON 저장
            try:
                user_data_dir = os.path.join(self.base_dir, "user_data")
                os.makedirs(user_data_dir, exist_ok=True)
                
                safe_author = "".join([c for c in v_name if c.isalpha() or c.isdigit() or c==' ']).strip()
                save_filename = f"{safe_author}_saved.json"
                save_filepath = os.path.join(user_data_dir, save_filename)
                
                save_payload = {
                    "author": v_name,
                    "basic_record": author_details[v_name]["basic"],
                    "modern_record": author_details[v_name]["modern"],
                    "works": works_list
                }
                
                with open(save_filepath, 'w', encoding='utf-8') as sf:
                    json.dump(save_payload, sf, ensure_ascii=False, indent=2)
                print(f"새로운 분석 결과 자동 저장 성공: {save_filepath}")
            except Exception as save_err:
                print(f"결과 자동 저장 중 실패: {save_err}")
        
        # 5.5 과거 분석 결과(비교군) 데이터셋 병합
        # 5.5 과거 분석 결과(비교군) 데이터셋 병합
        past_groups = {}
        for past in self.loaded_past_results:
            p_data = past["data"]
            p_author = p_data.get("author") or "미상"
            if p_author not in past_groups:
                past_groups[p_author] = []
            past_groups[p_author].append(p_data)
            
        for p_author, p_list in past_groups.items():
            merged_works = []
            for p_data in p_list:
                merged_works.extend(p_data.get("works") or [])
                
            basic_keys = [
                "평균문장길이_자수", "평균어절길이_글자수", "어휘다양도_TTR",
                "명사형종결_비율", "계사형종결_비율", "동사형종결_비율",
                "명사_비율", "동사_비율", "형용사_비율", "조사_비율", "어미_비율",
                "일반명사_비율", "의존명사_비율", "일반동사_비율", "보조동사_비율", "일반형용사_비율",
                "관형사형어미_비율", "명사형어미_비율"
            ]
            
            total_works = 0
            for p_data in p_list:
                b_rec = p_data.get("basic_record") or {}
                b_meta = b_rec.get("metadata") or {}
                if isinstance(b_meta, dict):
                    total_works += b_meta.get("total_works", 1)
                else:
                    total_works += 1
                    
            avg_basic = {}
            for key in basic_keys:
                vals = []
                for p_data in p_list:
                    b_rec = p_data.get("basic_record") or {}
                    val = None
                    if key in b_rec:
                        val = b_rec[key]
                    else:
                        if key == "평균문장길이_자수":
                            val = b_rec.get("sentence_statistics", {}).get("sentence_char_stats", {}).get("mean")
                        elif key == "평균어절길이_글자수":
                            val = b_rec.get("pos_ratios", {}).get("avg_word_len")
                        elif key == "어휘다양도_TTR":
                            val = b_rec.get("lexical_statistics", {}).get("average_ttr")
                        elif key == "명사형종결_비율":
                            val = b_rec.get("sentence_ending_statistics", {}).get("noun_style_ratio")
                        elif key == "계사형종결_비율":
                            val = b_rec.get("sentence_ending_statistics", {}).get("copula_style_ratio")
                        elif key == "동사형종결_비율":
                            val = b_rec.get("sentence_ending_statistics", {}).get("verb_style_ratio")
                        elif key in ["명사_비율", "동사_비율", "형용사_비율", "조사_비율", "어미_비율", "일반명사_비율"]:
                            pos_key = "nouns_ratio" if key in ["명사_비율", "일반명사_비율"] else \
                                      "verbs_ratio" if key == "동사_비율" else \
                                      "adjectives_ratio" if key == "형용사_비율" else \
                                      "particles_ratio" if key == "조사_비율" else \
                                      "endings_ratio"
                            val = b_rec.get("pos_ratios", {}).get(pos_key)
                    if val is not None:
                        vals.append(float(val))
                avg_basic[key] = sum(vals) / len(vals) if vals else 0.0
                
            modern_keys = [
                "의미흐름_유사도", "개념유사도_평균", "당혹도_PPL",
                "버스트성_어절", "버스트성_글자", "네트워크밀도",
                "정보엔트로피", "가독성_LIX"
            ]
            avg_modern = {}
            for key in modern_keys:
                vals = []
                for p_data in p_list:
                    m_rec = p_data.get("modern_record") or {}
                    if key in m_rec and m_rec[key] is not None:
                        vals.append(float(m_rec[key]))
                avg_modern[key] = sum(vals) / len(vals) if vals else 0.0
                
            merged_endings = {}
            for p_data in p_list:
                b_rec = p_data.get("basic_record") or {}
                spec_stats = b_rec.get("specialized_statistics") or {}
                w_endings = spec_stats.get("ending_morphemes") or {}
                if not w_endings:
                    w_endings = b_rec.get("ending_morphemes") or {}
                if isinstance(w_endings, dict):
                    for morph, freq in w_endings.items():
                        merged_endings[morph] = merged_endings.get(morph, 0) + freq
            sorted_endings = dict(sorted(merged_endings.items(), key=lambda x: x[1], reverse=True)[:8])
            
            p_basic_profile = {
                "metadata": {
                    "file_name": "past_merged",
                    "author": p_author,
                    "title": "과거 비교군",
                    "year": "미상",
                    "total_works": total_works
                },
                "sentence_statistics": {
                    "sentence_char_stats": {
                        "mean": avg_basic["평균문장길이_자수"]
                    }
                },
                "sentence_ending_statistics": {
                    "noun_style_ratio": avg_basic["명사형종결_비율"],
                    "copula_style_ratio": avg_basic["계사형종결_비율"],
                    "verb_style_ratio": avg_basic["동사형종결_비율"],
                    "other_style_ratio": 0.0
                },
                "lexical_statistics": {
                    "average_ttr": avg_basic["어휘다양도_TTR"]
                },
                "pos_ratios": {
                    "nouns_ratio": avg_basic["명사_비율"],
                    "verbs_ratio": avg_basic["동사_비율"],
                    "adjectives_ratio": avg_basic["형용사_비율"],
                    "particles_ratio": avg_basic["조사_비율"],
                    "endings_ratio": avg_basic["어미_비율"],
                    "modifiers_ratio": 0.0
                },
                "specialized_statistics": {
                    "ending_morphemes": sorted_endings
                }
            }
            
            p_modern_profile = {
                "의미흐름_유사도": avg_modern["의미흐름_유사도"],
                "개념유사도_평균": avg_modern["개념유사도_평균"],
                "당혹도_PPL": avg_modern["당혹도_PPL"],
                "버스트성_어절": avg_modern["버스트성_어절"],
                "버스트성_글자": avg_modern["버스트성_글자"],
                "네트워크밀도": avg_modern["네트워크밀도"],
                "네트워크군집도": 0.0,
                "네트워크이행성": 0.0,
                "정보엔트로피": avg_modern["정보엔트로피"],
                "가독성_LIX": avg_modern["가독성_LIX"]
            }
            
            author_details[p_author] = {
                "basic": p_basic_profile,
                "modern": p_modern_profile,
                "works": merged_works
            }
            
            p_basic_rec = {
                "작가": p_author,
                "작품수": total_works,
                "평균문장길이_자수": avg_basic["평균문장길이_자수"],
                "평균어절길이_글자수": avg_basic["평균어절길이_글자수"],
                "어휘다양도_TTR": avg_basic["어휘다양도_TTR"],
                "명사형종결_비율": avg_basic["명사형종결_비율"],
                "계사형종결_비율": avg_basic["계사형종결_비율"],
                "동사형종결_비율": avg_basic["동사형종결_비율"],
                
                "명사_비율": avg_basic["명사_비율"],
                "동사_비율": avg_basic["동사_비율"],
                "형용사_비율": avg_basic["형용사_비율"],
                "조사_비율": avg_basic["조사_비율"],
                "어미_비율": avg_basic["어미_비율"],
                "일반명사_비율": avg_basic["일반명사_비율"],
                "의존명사_비율": 0.0,
                "일반동사_비율": 0.0,
                "보조동사_비율": avg_basic["보조동사_비율"],
                "일반형용사_비율": avg_basic["일반형용사_비율"],
                "관형사형어미_비율": avg_basic["관형사형어미_비율"],
                "명사형어미_비율": avg_basic["명사형어미_비율"]
            }
            
            p_modern_rec = {
                "작가": p_author,
                "의미흐름_유사도": avg_modern["의미흐름_유사도"],
                "개념유사도_평균": avg_modern["개념유사도_평균"],
                "당혹도_PPL": avg_modern["당혹도_PPL"],
                "버스트성_어절": avg_modern["버스트성_어절"],
                "버스트성_글자": avg_modern["버스트성_글자"],
                "네트워크밀도": avg_modern["네트워크밀도"],
                "정보엔트로피": avg_modern["정보엔트로피"],
                "가독성_LIX": avg_modern["가독성_LIX"]
            }
            
            if not any(r["작가"] == p_author for r in basic_metrics):
                basic_metrics.append(p_basic_rec)
            if not any(r["작가"] == p_author for r in modern_metrics):
                modern_metrics.append(p_modern_rec)
        
        # 6. data.js 쓰기
        enabled_metrics_json = json.dumps(enabled_metrics, ensure_ascii=False)
        basic_metrics_json = json.dumps(basic_metrics, ensure_ascii=False, indent=2)
        modern_metrics_json = json.dumps(modern_metrics, ensure_ascii=False, indent=2)
        author_details_json = json.dumps(author_details, ensure_ascii=False, indent=2)
        
        js_content = f"""// 문체 분석 웹 공개용 데이터셋 (자동 생성됨)
const ENABLED_METRICS = {enabled_metrics_json};

const BASIC_METRICS = {basic_metrics_json};

const MODERN_METRICS = {modern_metrics_json};

const AUTHOR_DETAILS = {author_details_json};
"""
        
        try:
            publish_dir = os.path.join(self.base_dir, "publish")
            os.makedirs(publish_dir, exist_ok=True)
            with open(data_js_path, 'w', encoding='utf-8') as file:
                file.write(js_content)
                
            # 백엔드에 보관된 최신 템플릿(index.html, app.js, style.css)을 최종 배포 폴더로 자동 복사 발행
            app_publish_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "publish")
            for fname in ["index.html", "app.js", "style.css"]:
                src_file = os.path.join(app_publish_dir, fname)
                dst_file = os.path.join(publish_dir, fname)
                if os.path.exists(src_file):
                    # 소스와 대상의 절대 경로가 다를 때만 복사 수행 (동일 경로 예외 방어)
                    if os.path.abspath(src_file) != os.path.abspath(dst_file):
                        try:
                            shutil.copy(src_file, dst_file)
                        except Exception as copy_err:
                            print(f"템플릿 {fname} 복사 발행 실패: {copy_err}")
                
            messagebox.showinfo("성공", "문체 분석이 완료되었습니다. 확인 버튼을 누르면 기본 웹 브라우저를 통해 대시보드가 열립니다.")
            
            # 기본 브라우저를 통해 대시보드 오픈
            clean_path = self.base_dir.replace('\\', '/')
            url = f"file:///{clean_path}/publish/index.html"
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("오류", f"결과 저장 혹은 대시보드 실행 중 실패: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SDGsStyleApp(root)
    root.mainloop()
