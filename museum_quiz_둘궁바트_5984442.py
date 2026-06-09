import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 960, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("행소박물관 퀴즈 게임")
clock = pygame.time.Clock()

# ── 다크 팔레트 ──────────────────────────────────────────────
BG0        = (14,  14,  14)   # 가장 어두운 배경
BG1        = (22,  22,  22)   # 패널 배경
BG2        = (30,  30,  30)   # 카드
BG3        = (38,  38,  38)   # 호버
BG4        = (48,  48,  48)   # 버튼
LINE       = (55,  55,  55)   # 테두리
TEXT0      = (232, 232, 232)  # 주 텍스트
TEXT1      = (160, 160, 160)  # 보조 텍스트
TEXT2      = (100, 100, 100)  # 힌트
GOLD       = (212, 168,  71)  # 점수
GREEN      = ( 78, 201, 148)  # 정답
GREEN_BG   = ( 20,  50,  38)
GREEN_LINE = ( 40,  90,  65)
RED        = (224, 108, 108)  # 오답
RED_BG     = ( 55,  20,  20)
RED_LINE   = ( 90,  40,  40)
BLUE       = (122, 173, 220)  # 정보

# ── 한국어 폰트 ───────────────────────────────────────────────
def get_font(size, bold=False):
    for fname in ["malgun gothic","malgunbd","gulim","dotum","nanum gothic",
                  "nanumgothic","applegothic","noto sans cjk kr","notosanscjkkr"]:
        try:
            f = pygame.font.SysFont(fname, size, bold=bold)
            if f.render("테스트", True, TEXT0).get_width() > 10:
                return f
        except Exception:
            pass
    return pygame.font.SysFont("arial", size, bold=bold)

QUESTIONS = [
    {
        "exhibit":      "행소박물관 개관",
        "description":  "계명대학교 행소박물관은\n대구광역시에 위치한 대학 박물관입니다.",
        "question":     "행소박물관은 몇 년에 개관하였습니까?",
        "options":      ["1975년", "1978년", "1982년", "2004년"],
        "answer": 1,
    },
    {
        "exhibit":      "최초 캠퍼스",
        "description":  "박물관이 처음 문을 열었던\n계명대학교 캠퍼스입니다.",
        "question":     "박물관이 처음 위치했던 캠퍼스는 어디입니까?",
        "options":      ["서서캠퍼스", "동산캠퍼스", "대명캠퍼스", "달구벌캠퍼스"],
        "answer": 2,
    },
    {
        "exhibit":      "현재 위치 - 서서캠퍼스",
        "description":  "2004년 5월 20일 새 건물로\n이전하여 현재에 이르고 있습니다.",
        "question":     "박물관이 현재 위치한 캠퍼스는 어디입니까?",
        "options":      ["대명캠퍼스", "서서캠퍼스", "동산캠퍼스", "수성캠퍼스"],
        "answer": 1,
    },
    {
        "exhibit":      "진주성도 (보물)",
        "description":  "행소박물관이 소장한\n국가 지정 보물 유물입니다.",
        "question":     "행소박물관이 보유한 보물급 유물은 무엇입니까?",
        "options":      ["부여성도", "진주성도", "서울궁도", "경주사찰도"],
        "answer": 1,
    },
    {
        "exhibit":      "민화 컬렉션",
        "description":  "행소박물관의 대표 소장품 중 하나인\n수준 높은 민화 컬렉션입니다.",
        "question":     "박물관이 소장하고 있는 민화는 몇 점 이상입니까?",
        "options":      ["50점 이상", "100점 이상", "170점 이상", "300점 이상"],
        "answer": 2,
    },
    {
        "exhibit":      "상설전시실",
        "description":  "박물관 내 상시 운영되는\n전시실 구성입니다.",
        "question":     "행소박물관의 상설전시실은 몇 개입니까?",
        "options":      ["1개", "2개", "3개", "4개"],
        "answer": 1,
    },
    {
        "exhibit":      "ICOM 가입",
        "description":  "박물관이 가입한\n국제 박물관 기구입니다.",
        "question":     "박물관이 1982년에 가입한 국제기구는 무엇입니까?",
        "options":      ["UNESCO", "ICOM", "WHO", "UN"],
        "answer": 1,
    },
    {
        "exhibit":      "박물관 위치 도시",
        "description":  "행소박물관이 위치한\n대한민국의 광역시입니다.",
        "question":     "행소박물관이 위치한 도시는 어디입니까?",
        "options":      ["서울", "부산", "대구", "인천"],
        "answer": 2,
    },
    {
        "exhibit":      "계명대학교",
        "description":  "행소박물관을 운영하는\n대학교입니다.",
        "question":     "행소박물관을 운영하는 대학교는 어디입니까?",
        "options":      ["서울대학교", "계명대학교", "부산대학교", "연세대학교"],
        "answer": 1,
    },
    {
        "exhibit":      "상설전시 유물",
        "description":  "박물관 상설전시에는\n다양한 시대의 유물이 전시되어 있습니다.",
        "question":     "상설전시에 전시된 유물의 시대 범위는?",
        "options":      ["조선시대만", "근현대만", "구석기~조선시대", "가야시대만"],
        "answer": 2,
    },
]

# ── 헬퍼 ─────────────────────────────────────────────────────
def draw_rect_border(surf, color, rect, width=1, radius=6):
    pygame.draw.rect(surf, color, rect, width, border_radius=radius)

def draw_rect_fill(surf, color, rect, radius=6):
    pygame.draw.rect(surf, color, rect, border_radius=radius)

def draw_text(surf, text, font, color, x, y):
    s = font.render(text, True, color)
    surf.blit(s, (x, y))
    return s.get_width()

def draw_text_center(surf, text, font, color, cx, y):
    s = font.render(text, True, color)
    surf.blit(s, (cx - s.get_width()//2, y))

def draw_text_wrapped(surf, text, font, color, x, y, max_w, spacing=5):
    ty = y
    for para in text.split('\n'):
        words = para.split(' ')
        line = ''
        for w in words:
            test = line + w + ' '
            if font.size(test)[0] > max_w and line:
                s = font.render(line.strip(), True, color)
                surf.blit(s, (x, ty))
                ty += font.get_height() + spacing
                line = w + ' '
            else:
                line = test
        if line.strip():
            s = font.render(line.strip(), True, color)
            surf.blit(s, (x, ty))
            ty += font.get_height() + spacing
    return ty

def draw_progress_bar(surf, x, y, w, h, pct, bg, fg, radius=None):
    r = radius if radius is not None else h//2
    pygame.draw.rect(surf, bg, (x, y, w, h), border_radius=r)
    fw = max(0, int(w * pct))
    if fw > 0:
        pygame.draw.rect(surf, fg, (x, y, fw, h), border_radius=r)

def draw_button(surf, text, rect, bg, hover_bg, border, text_col, font, mouse, radius=6):
    hov = rect.collidepoint(mouse)
    draw_rect_fill(surf, hover_bg if hov else bg, rect, radius)
    draw_rect_border(surf, border, rect, 1, radius)
    s = font.render(text, True, text_col)
    surf.blit(s, s.get_rect(center=rect.center))
    return hov

# ── 인트로 화면 ───────────────────────────────────────────────
def screen_intro():
    f_title = get_font(52, bold=True)
    f_sub   = get_font(16)
    f_label = get_font(13)
    f_btn   = get_font(18, bold=True)
    btn = pygame.Rect(WIDTH//2 - 150, 460, 300, 52)

    while True:
        mouse = pygame.mouse.get_pos()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if btn.collidepoint(e.pos):
                    return

        screen.fill(BG0)

        # 상단 얇은 라인
        pygame.draw.line(screen, LINE, (0, 0), (WIDTH, 0), 1)

        # 왼쪽 세로 액센트
        pygame.draw.rect(screen, LINE, (60, 100, 1, 280))

        # 제목
        draw_text(screen, "행소박물관", f_title, TEXT0, 80, 110)
        draw_text(screen, "퀴즈  게임", f_title, TEXT2, 80, 175)

        # 구분선
        pygame.draw.line(screen, LINE, (80, 255), (400, 255), 1)

        # 설명
        draw_text(screen, "계명대학교 행소박물관에 대한 지식을 확인해 보세요.", f_sub, TEXT2, 80, 272)

        # 스탯 칩
        chips = [
            f"총 {len(QUESTIONS)}문제",
            "문제당 20점",
            f"만점 {len(QUESTIONS)*20}점",
            "랜덤 셔플",
        ]
        cx = 80
        for chip in chips:
            s = f_label.render(chip, True, TEXT1)
            cw = s.get_width() + 24
            r = pygame.Rect(cx, 315, cw, 30)
            draw_rect_fill(screen, BG2, r, 5)
            draw_rect_border(screen, LINE, r, 1, 5)
            screen.blit(s, (cx+12, 315+7))
            cx += cw + 8

        # 버튼
        draw_button(screen, "게임  시작", btn, BG3, BG4, LINE, TEXT0, f_btn, mouse, 6)

        # 하단 레이블
        draw_text_center(screen, "계명대학교  행소박물관", f_label, TEXT2, WIDTH//2, HEIGHT - 28)

        pygame.display.flip()
        clock.tick(60)


# ── 문제 화면 ─────────────────────────────────────────────────
def screen_question(q_index, score):
    q          = QUESTIONS[q_index]
    f_label    = get_font(12)
    f_exhibit  = get_font(13)
    f_q        = get_font(18, bold=True)
    f_desc     = get_font(14)
    f_opt      = get_font(16)
    f_info     = get_font(14)
    f_feedback = get_font(15, bold=True)
    f_next     = get_font(15, bold=True)

    selected  = None
    answered  = False
    correct   = False
    nums      = ["①", "②", "③", "④"]

    # 레이아웃
    CARD_X, CARD_Y, CARD_W, CARD_H = 40, 80, 400, 480
    OPT_X  = 470
    OPT_Y  = 160
    OPT_W  = 450
    OPT_H  = 54
    OPT_GAP = 10
    btn_rects = [pygame.Rect(OPT_X, OPT_Y + i*(OPT_H+OPT_GAP), OPT_W, OPT_H) for i in range(4)]
    next_rect = pygame.Rect(OPT_X + OPT_W//2 - 120, 570, 240, 44)

    while True:
        mouse = pygame.mouse.get_pos()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if not answered:
                    for i, r in enumerate(btn_rects):
                        if r.collidepoint(e.pos):
                            selected = i
                            answered = True
                            correct  = (i == q["answer"])
                if answered and next_rect.collidepoint(e.pos):
                    return correct

        screen.fill(BG0)

        # ── 상단 바
        pygame.draw.rect(screen, BG1, (0, 0, WIDTH, 56))
        pygame.draw.line(screen, LINE, (0, 56), (WIDTH, 56), 1)

        # 카운터
        counter_txt = f"문제  {q_index+1:02d} / {len(QUESTIONS):02d}"
        draw_text(screen, counter_txt, f_label, TEXT2, 20, 20)

        # 점수
        score_s = f_info.render(f"{score} pt", True, GOLD)
        screen.blit(score_s, score_s.get_rect(right=WIDTH-20, centery=28))

        # 진행 바
        draw_progress_bar(screen, 0, 54, WIDTH, 3, (q_index+1)/len(QUESTIONS), BG3, TEXT2, 0)

        # ── 왼쪽 카드
        draw_rect_fill(screen, BG1, pygame.Rect(CARD_X, CARD_Y, CARD_W, CARD_H), 8)
        draw_rect_border(screen, LINE, pygame.Rect(CARD_X, CARD_Y, CARD_W, CARD_H), 1, 8)

        # 전시물 이름 (작은 레이블)
        pygame.draw.circle(screen, TEXT2, (CARD_X+22, CARD_Y+26), 4)
        draw_text(screen, q["exhibit"], f_exhibit, TEXT2, CARD_X+34, CARD_Y+16)
        pygame.draw.line(screen, LINE, (CARD_X+16, CARD_Y+48), (CARD_X+CARD_W-16, CARD_Y+48), 1)

        # 질문 (카드 안)
        draw_text_wrapped(screen, q["question"], f_q, TEXT0, CARD_X+20, CARD_Y+66, CARD_W-40, 6)

        # 설명
        pygame.draw.line(screen, LINE, (CARD_X+16, CARD_Y+180), (CARD_X+CARD_W-16, CARD_Y+180), 1)
        draw_text_wrapped(screen, q["description"], f_desc, TEXT2, CARD_X+20, CARD_Y+196, CARD_W-40, 5)

        # ── 오른쪽 선택지
        for i, (r, opt) in enumerate(zip(btn_rects, q["options"])):
            label = f"  {nums[i]}   {opt}"
            if not answered:
                hov = r.collidepoint(mouse)
                draw_rect_fill(screen, BG3 if hov else BG1, r, 6)
                draw_rect_border(screen, (80,80,80) if hov else LINE, r, 1, 6)
                s = f_opt.render(label, True, TEXT0 if hov else TEXT1)
            else:
                if i == q["answer"]:
                    draw_rect_fill(screen, GREEN_BG, r, 6)
                    draw_rect_border(screen, GREEN_LINE, r, 1, 6)
                    s = f_opt.render(label, True, GREEN)
                elif i == selected and i != q["answer"]:
                    draw_rect_fill(screen, RED_BG, r, 6)
                    draw_rect_border(screen, RED_LINE, r, 1, 6)
                    s = f_opt.render(label, True, RED)
                else:
                    draw_rect_fill(screen, BG1, r, 6)
                    draw_rect_border(screen, LINE, r, 1, 6)
                    s = f_opt.render(label, True, TEXT2)
            screen.blit(s, s.get_rect(midleft=(r.x+10, r.centery)))

        # 피드백
        if answered:
            if correct:
                fb_txt = "✓  정답입니다!  +20점"
                fb_col = GREEN
                fb_bg  = GREEN_BG
                fb_line= GREEN_LINE
            else:
                fb_txt = f"✗  오답!  정답: {q['options'][q['answer']]}"
                fb_col = RED
                fb_bg  = RED_BG
                fb_line= RED_LINE

            fb_r = pygame.Rect(OPT_X, OPT_Y + 4*(OPT_H+OPT_GAP) + 6, OPT_W, 42)
            draw_rect_fill(screen, fb_bg, fb_r, 6)
            draw_rect_border(screen, fb_line, fb_r, 1, 6)
            fb_s = f_feedback.render(fb_txt, True, fb_col)
            screen.blit(fb_s, fb_s.get_rect(midleft=(fb_r.x+16, fb_r.centery)))

            lbl = "다음 문제" if q_index < len(QUESTIONS)-1 else "결과 보기"
            draw_button(screen, lbl, next_rect, BG3, BG4, LINE, TEXT0, f_next, mouse, 6)

        pygame.display.flip()
        clock.tick(60)


# ── 결과 화면 ─────────────────────────────────────────────────
def screen_result(score, total):
    f_label  = get_font(13)
    f_big    = get_font(64, bold=True)
    f_grade  = get_font(22, bold=True)
    f_detail = get_font(15)
    f_btn    = get_font(17, bold=True)
    max_score = total * 20
    pct       = score / max_score
    btn_retry = pygame.Rect(WIDTH//2 - 240, 490, 220, 50)
    btn_quit  = pygame.Rect(WIDTH//2 +  20, 490, 220, 50)

    if pct == 1.0:   grade, gcol = "완벽합니다! 만점!", GOLD
    elif pct >= 0.8: grade, gcol = "훌륭합니다!",        GREEN
    elif pct >= 0.6: grade, gcol = "잘 하셨습니다!",     BLUE
    else:            grade, gcol = "다시 도전해 보세요!", RED

    while True:
        mouse = pygame.mouse.get_pos()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if btn_retry.collidepoint(e.pos): return True
                if btn_quit.collidepoint(e.pos):  return False

        screen.fill(BG0)
        pygame.draw.line(screen, LINE, (0, 0), (WIDTH, 0), 1)

        # 왼쪽 세로 액센트
        pygame.draw.rect(screen, LINE, (WIDTH//2 - 300, 100, 1, 320))

        # 최종 점수 레이블
        draw_text(screen, "최종  점수", f_label, TEXT2, WIDTH//2 - 290, 120)

        # 점수 숫자
        sc_s = f_big.render(str(score), True, TEXT0)
        screen.blit(sc_s, (WIDTH//2 - 290, 145))
        dm_s = f_detail.render(f"/ {max_score}", True, TEXT2)
        screen.blit(dm_s, (WIDTH//2 - 290 + sc_s.get_width() + 8, 195))

        # 등급
        g_s = f_grade.render(grade, True, gcol)
        screen.blit(g_s, (WIDTH//2 - 290, 240))

        # 상세
        detail = f"{total}문제 중 {score//20}문제 정답  ·  정답률 {int(pct*100)}%"
        draw_text(screen, detail, f_detail, TEXT2, WIDTH//2 - 290, 285)

        # 진행 바
        pygame.draw.line(screen, LINE, (WIDTH//2 - 290, 325), (WIDTH//2 + 290, 325), 1)
        bar_w = 580
        bar_x = WIDTH//2 - bar_w//2
        draw_progress_bar(screen, bar_x, 340, bar_w, 3, pct, BG3, TEXT1, 0)

        # 버튼
        draw_button(screen, "다시  도전", btn_retry, BG3, BG4, LINE, TEXT0, f_btn, mouse, 6)
        draw_button(screen, "게임  종료", btn_quit,  BG1, BG2, LINE, TEXT2, f_btn, mouse, 6)

        # 하단
        draw_text_center(screen, "계명대학교  행소박물관", f_label, TEXT2, WIDTH//2, HEIGHT - 28)

        pygame.display.flip()
        clock.tick(60)


# ── 메인 ──────────────────────────────────────────────────────
def main():
    q_list = QUESTIONS[:]
    while True:
        screen_intro()
        score = 0
        random.shuffle(q_list)
        for i in range(len(q_list)):
            QUESTIONS[i] = q_list[i]
        for i in range(len(QUESTIONS)):
            if screen_question(i, score):
                score += 20
        if not screen_result(score, len(QUESTIONS)):
            pygame.quit()
            sys.exit()

if __name__ == "__main__":
    main()
