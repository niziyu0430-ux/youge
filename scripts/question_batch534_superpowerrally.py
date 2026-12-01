"""超能集结：守护家园的 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SRHG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Happy Games 的 Steam 简中店铺",
           "https://store.steampowered.com/app/5324790/Superpower_Rally_Home_Guard/?l=schinese",
           "白天黑夜两种模式、选核心植物、收集开启超级植物及技能、阳光球资源和图鉴。",
           "单人 Windows 原生本体，不混《植物大战僵尸》或同样画风的其它产品。"),
    source("ach", "Steam 简中成就 · 章节和养成",
           "https://steamcommunity.com/achievements/5324790?l=schinese",
           "第1章、第2章、第3章等章节以及一个或多个植物到二级。",
           "只采用线上公开的成就定义，未比较当前激活数量。"),
    source("night", "官方截图 · 夜里的长方形庭院",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/c161c9bb9cb4cd8e79b7509ac37d539c9342571e/ss_c161c9bb9cb4cd8e79b7509ac37d539c9342571e.1920x1080.jpg?t=1793100372",
           "暗灰地、蓝白格、植物卡通色彩、右下红屋与底部 EXP，顶部 Wave 15/20。",
           "只用界面和实景变化。"),
    source("ring", "官方截图 · 夜院的橙圈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/543a519c3915415e7069b53c701977b1682aeb01/ss_543a519c3915415e7069b53c701977b1682aeb01.1920x1080.jpg?t=1793100372",
           "灰树、橙色轮廓、场边植物以及阳光数量。",
           "只描述颜色与背景，不推定光圈的具体效果。"),
    source("day", "官方截图 · 白天纸色院子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/5f02e09393b7ba34c75d13f5c0d7062e94f4d99b/ss_5f02e09393b7ba34c75d13f5c0d7062e94f4d99b.1920x1080.jpg?t=1793100372",
           "浅灰树和白色底色，围栏和右下屋子，顶部 Wave 12/15。",
           "底色是可见画面，不推定模式切换与波数固定关联。"),
    source("combo", "官方截图 · 夜里黄色连击字样",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/db61c4b64d6705630ead6776487b8e1f61f39876/ss_db61c4b64d6705630ead6776487b8e1f61f39876.1920x1080.jpg?t=1793100372",
           "顶部波次、绿色角色和发亮的游戏 Combo 数字。",
           "只问界面反馈，不转录具体打法。"),
    source("walls", "官方截图 · 白天庭院的红围边",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/3a44042040745c4dce9013912cca599b38e3f644/ss_3a44042040745c4dce9013912cca599b38e3f644.1920x1080.jpg?t=1793100372",
           "红栏、植物形状、白灰背景与下方进度。",
           "只用可见形状与美术。"),
    source("prep", "官方截图 · 战前准备",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/63cc61e33949479940839c9772c3d442b09e6770/ss_63cc61e33949479940839c9772c3d442b09e6770.1920x1080.jpg?t=1793100372",
           "阳光数、刷新和开战、加阳光图标、香蕉歌手重复图、3/6 超级植物进度。",
           "不推定未显示选项的作用或上线价格。"),
    source("skills", "官方截图 · 选择一个技能",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/70843211797224157d8828e19ffd8245dd581a47/ss_70843211797224157d8828e19ffd8245dd581a47.1920x1080.jpg?t=1793100372",
           "每波阳光 +10、立即获得 30 阳光，与小蘑菇的专属图标。",
           "实际游戏内虚构资源，无现实金钱。"),
    source("roster", "官方截图 · 植物名单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/f2f8cfc0241f6d98cb660852dc1e1ea4bbe4e19e/ss_f2f8cfc0241f6d98cb660852dc1e1ea4bbe4e19e.1920x1080.jpg?t=1793100372",
           "已上阵和已拥有；小蘑菇、紫甘蓝投手、西瓜力士、香蕉歌手、棉花、莲花、胆小蘑菇等确切卡名。",
           "局外卡片，不采用植物真实结构或种植方法。"),
    source("shy", "官方截图 · 胆小蘑菇详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5324790/88b0b05c50ecb8f5094233f25fbec45d24d630a9/ss_88b0b05c50ecb8f5094233f25fbec45d24d630a9.1920x1080.jpg?t=1793100372",
           "植物详情的等级、碎片条、三五七级锁和黄色升级键。",
           "不转述游戏里伤害或非现实毒雾的细节。"),
]


GROUPS = [
    ("要带哪棵植物", "用正式图鉴实际出现的卡选择或观察。", [
        ("小蘑菇和香蕉歌手", "名单上有小蘑菇和香蕉歌手，你想带谁？",
         [("用小蘑菇，先把熟悉的植物玩顺", "t"), ("试香蕉歌手，想看看它的样子和节奏", "i")], "roster"),
        ("上阵卡里西瓜", "西瓜力士在上阵栏，你先做什么？",
         [("先看它的卡面和占用位置", "navigation_information_review"), ("围着它试一次新阵容", "b")], "roster store"),
        ("捡回莲花或者棉花", "刚认到莲花和棉花，你更想？",
         [("挑喜欢的造型放进上阵栏", "a"), ("先都看看详情，读完再选", "management_status_review")], "roster"),
    ]),
    ("阳光球先怎么用", "使用实际随机技能与阳光消费界面。", [
        ("现在三十还是每波十", "技能给你“现在加30阳光”和“每波加10”，你选？",
         [("选这轮立刻有的", "f"), ("选后面每波都有的", "y")], "skills"),
        ("阳光能换一株", "阳光只够放一株新植物，你会？",
         [("补现在看得上的那株", "q"), ("先攒着，想留给固定搭配", "y")], "prep store"),
        ("准备阶段的刷新", "备战页还剩些阳光，下方可刷新。你会？",
         [("刷一次，看看能否见到想试的植物", "i"), ("留着阳光，先开当前这一轮", "y")], "prep store"),
    ]),
    ("超级植物进度", "给开局可答题，同时确认具象的 3/6 界面。", [
        ("开局选核心", "新一局要选自己想养的核心植物，你怎么挑？",
         [("挑一直想试的新植物", "i"), ("继续用最熟的那株", "t")], "store"),
        ("左侧3/6", "左边显示超级植物 3/6，你会？",
         [("优先找剩下的同种植物", "c"), ("先把眼前这一波做完", "q")], "prep store"),
        ("新技能开了", "超级植物终于把技能打开，你下一步？",
         [("马上试试新效果", "f"), ("先看看还缺哪些植物类型", "c")], "store prep"),
    ]),
    ("升级前看详情", "使用胆小蘑菇锁和普通列表的真实选择。", [
        ("蘑菇的等级锁", "胆小蘑菇有几段还锁着，你先看？",
         [("看哪一段最先能解锁", "g"), ("先回名单看另一株已熟悉的", "r")], "shy roster"),
        ("只养到第二级", "小蘑菇已经二级了，你打算？",
         [("继续升它，想知道还能长什么", "g"), ("先把另一个植物也养到二级", "c")], "roster ach"),
        ("详情碎片不够", "详情里的碎片条还空着，你会？",
         [("再攒一些，留给喜欢的这株", "g"), ("先看手上有资格升级的其它株", "management_status_review")], "roster shy"),
    ]),
    ("一天还是一夜", "日夜模式确证，有只体验过一侧的替换。", [
        ("只再玩一局", "现在只想再玩一次，你会？",
         [("选白天，白底下好看清", "a"), ("选黑夜，看看植物配色怎样变", "w")], "store day night"),
        ("第一张灰背景", "刚碰到灰色夜院，你会先？",
         [("看看植物角色在暗底上有多明显", "a"), ("留意右下小屋边有几处标记", "navigation_information_review")], "night ring"),
        ("白天红围栏", "看到白天是红栏白地，你先注意？",
         [("看看边线把植物围成什么形状", "a"), ("先跟着上面的波次", "q")], "walls day"),
    ]),
    ("看一下能力", "区分明确有推荐、资源卡和专属选择。", [
        ("两个卡上有小标", "技能窗口两项带推荐标，你会？",
         [("先读小蘑菇那项和现在是否搭", "b"), ("试一下没标的即时阳光", "i")], "skills"),
        ("三项弹出来", "首波就弹技能让你选，你先做？",
         [("看有无给这轮留点资源的", "y"), ("先看哪项跟当前核心植物最配", "b")], "skills prep"),
        ("认不清技能图标", "小蘑菇和两张阳光卡在一块儿，你先？",
         [("看图标上画了什么", "f"), ("读完文字再试想要的", "navigation_information_review")], "skills"),
    ]),
    ("波数和游戏节奏", "真实界面可选关注点。", [
        ("快到十五波", "顶上快到十五波，你留意什么？",
         [("看这轮是不是就快结束了", "q"), ("看底下 EXP 有没有再往上走", "f")], "day walls"),
        ("黄色Combo", "看见黄色连击字突然变大，你会？",
         [("看看这局数字有没有继续涨", "f"), ("先接着玩，不管这个提示", "pace_flexible")], "combo"),
        ("备战页的两株植物", "这一波完成，准备页有两种植物可用，你先？",
         [("把想养成核心的植物补进去", "g"), ("不动旧的，选没用过的一株试试", "i")], "prep store"),
    ]),
    ("一局结束之后", "常规章节和局外面板真实选择。", [
        ("第一章过去", "第一章通关后，你先？",
         [("继续开第二章看看变化", "w"), ("回植物页整理已上阵那几株", "management_status_review")], "ach roster"),
        ("没过关仍有资源", "没过这章但攒到了资源，你偏向？",
         [("先回去养常用那株", "g"), ("保留旧阵，马上重试这关", "t")], "store"),
        ("还差一个二级目标", "看到二级植物的那个目标，你想？",
         [("再把另一株也养到二级", "c"), ("继续打当前章节再回来看", "q")], "ach roster"),
    ]),
    ("庭院色彩记忆", "分别回想白天、黑夜和红屋的小细节。", [
        ("黑夜颜色很集中", "想起黑夜那局，你记得什么？",
         [("灰树围着彩色植物，有反差", "a"), ("顶部那些计数还能很好认", "f")], "night combo"),
        ("白日红栏很醒目", "白色院子哪一点最难忘？",
         [("红栏配白地，像把画面框起来", "a"), ("植物颜色跳出来，能认出每一株", "r")], "walls day"),
        ("角落红屋", "右下那座小屋给你什么感觉？",
         [("像在守着一个小小的家", "h"), ("隔着一整块灰地也能立刻找到", "f")], "night prep"),
    ]),
    ("这些植物怎么记住", "以实物画面和角色卡回顾兴趣。", [
        ("点开胆小蘑菇", "说起胆小蘑菇，你记得？",
         [("那根长柄和紫帽的样子", "a"), ("它自己的等级预告一条条写着", "g")], "shy"),
        ("香蕉和西瓜", "看到香蕉歌手和西瓜力士同场，哪点最有意思？",
         [("站在一起像两个性格不同的人", "r"), ("水果还能做成颜色这么不一样的卡", "a")], "roster"),
        ("名册里的棉花", "名册里什么最容易让你多看一眼？",
         [("棉花那团白簇的卡面", "a"), ("空缺处还有哪些植物没收", "c")], "roster store"),
    ]),
    ("资源与技能回想", "三种已实装反馈带来的不同乐趣。", [
        ("每次都来一点", "碰到每波加阳光那个选项，你喜欢它哪里？",
         [("按每波推进，资源有节奏地长", "y"), ("看它一次次显示结果", "f")], "skills prep"),
        ("核心又齐了几株", "核心植物计数凑齐以后，你觉得？",
         [("几株一样的真的凑出新东西", "c"), ("终于能试一下那个新能力", "i")], "prep store"),
        ("技能卡不一样", "技能每次选的不完全相同，为什么你还愿意试？",
         [("手上的植物总有几种新搭法", "b"), ("想看下一次三张卡会出来什么", "w")], "skills store"),
    ]),
    ("再开时怎么选", "选择下一章、布景或新的植物核心。", [
        ("下局换核心", "下次开新局，你主要想？",
         [("换个没当过核心的植物", "i"), ("把常用核心再练一轮", "t")], "store"),
        ("有白天也有晚上", "玩了几局以后，你惦记？",
         [("换一种日夜光线看院子", "a"), ("把某个模式的进度向前走", "q")], "store day night"),
        ("再认一种", "想回来翻植物页，通常是为了？",
         [("继续找到不同的植物卡", "c"), ("慢慢把最喜欢的一株养起来", "g")], "roster shy store"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SRHGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SRHG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的虚构植物、阳光球、庭院画面、技能和长期成长偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="superpowerrallyhomeguardsteam", title="超能集结：守护家园", game_ids=["steam-5324790"],
    scope="Happy Games 于 2026 年 10 月发行的 Steam Windows 单人本体《超能集结：守护家园 / Superpower Rally: Home Guard》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "采用 Steam 既有日夜、核心植物和不同强化进度，核到准确名称的小蘑菇、香蕉歌手、西瓜力士、棉花等。",
        "同槽用低等级和首轮画面给未解锁高级植物的玩家替换。无真实作战、爆炸或收费话题。",
    ],
    modes=[dict(id='default', label="超能集结：守护家园 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
