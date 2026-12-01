"""Star Force Legacy Collection on Windows, all three included numbered titles."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'STARFORCE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Capcom Steam 简中正式本体",
           "https://store.steampowered.com/app/3500390/?l=schinese",
           "Windows 发行；七本、主角、界面布局和滚动、移速、遇敌率、战后满血、内置原曲重编、卡牌艺廊。",
           "普通本体，无需付费待机模型和音乐扩展。"),
    source("FAQ", "Capcom Steam 常见问题",
           "https://www.capcom-support.com/hc/en-us/articles/26328322753692-Mega-Man-Star-Force-Legacy-Collection-Frequently-Asked-Questions-Steam",
           "官方说明触控改为PC操作、布局选择、经典故事与合集辅助、可选滤镜和追加卡。",
           "PC支持键盘和指定手柄；不假设鼠标。"),
    source("TRAILER", "Capcom 正式合集预告",
           "https://www.youtube.com/watch?v=Q073yGVIyQ0",
           "七版菜单和主角变身、三维格子、艺廊；标出可选人物DLC。",
           "不以预告中DLC装扮作为本体功能。"),
    source("BOND", "Capcom 发售介绍",
           "https://news.capcomusa.com/2026/03/27/mega-man-star-force-legacy-collection-is-now-available/",
           "剧中星河昴与沃洛克相识、融合，可以在电波世界行动，游戏角色的兄弟纽带和战斗卡。",
           "只问单机剧情和人物。"),
    source("ONE", "Capcom 初代飞马手册",
           "https://static.capcom.com/megaman/starforce/MMSF_PEGASUS_manual.pdf#page=3",
           "游戏内卡牌组合界面、战斗卡文件夹、卫星管理者试炼、获得对应星力卡并变身。",
           "合集沿用旧单机系统，不使用DS按键。"),
    source("ONEMAP", "Capcom 初代飞马手册的地图章节",
           "https://static.capcom.com/megaman/starforce/MMSF_PEGASUS_manual.pdf#page=6",
           "回音镇包含小学、瞭望台，后者是昴和沃洛克相遇地。",
           "不使用旧掌机跨卡功能。"),
    source("FAV", "Capcom 初代飞马手册的资料夹章节",
           "https://static.capcom.com/megaman/starforce/MMSF_PEGASUS_manual.pdf#page=4",
           "可编辑战斗卡资料夹、选六张常用卡、显示角色关系。",
           "不要求与他人交换。"),
    source("TWO", "Capcom 2代战狂×恐龙手册",
           "https://static.capcom.com/megaman/manuals/DS_MMSF2SManual.pdf#page=7",
           "2代双版本在初建存档选战狂或恐龙；单机继承资料夹、战斗动作。",
           "合集界面改版，选版事实保留，不指示具体DS按键。"),
    source("TWOME", "Capcom 2代战狂×忍者手册的个人页面",
           "https://static.capcom.com/megaman/manuals/DS_MMSF2NManual.pdf#page=13",
           "个人资料页面、当地角色纽带、邮件和资料夹入口。",
           "只用游戏内虚构人物，不要求账号、朋友或外部联系。"),
    source("THREE", "Capcom 3代版本官方支持",
           "https://www.capcom.co.jp/support/faq/platform_othersgames_nintendods_ryusei3_037408.html",
           "黑色王牌和红色鬼牌终极造型不同，噪声倾向与Giga级卡也不同。",
           "沿用原版设计和合集版姓名，选择挡位按对应版本。"),
    source("FIRSTMAP", "2026 合集飞马版瞭望台和音乐会实录",
           "https://www.youtube.com/watch?v=1a9YlpwUErQ",
           "索妮娅（响美空）回想往事，和昴到太空研究所，最终在瞭望台演出。",
           "使用比英文角色名更符合中文版的响美空。", "firsthand"),
    source("SECONDMAP", "Steam 合集三代卡片和地图亲玩记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3731829086",
           "2代有雪山度假区、旅店、电影院、博物馆等，图里见到相应场景，3代也列真实地名。",
           "英版范围与简中一致，题面用雪山、商场之类可辨对象。", "firsthand"),
    source("PLAY", "Steam 合集原生版逐作亲玩记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3797318544",
           "2代壁纸、最佳连招及传奇卡，3代火箭、科学社、终极形态和预设资料夹，1—3代都有额外卡和委托。",
           "只写单人故事和界面，无暗号或真实网络操作。", "firsthand"),
    source("ART", "Capcom Town 本体介绍",
           "https://us-store.captown.capcom.com/products/1537645-us",
           "艺廊有官方画稿、草图和战斗卡牌原图，音乐播放器收录原编和重新编曲。",
           "本体通用，无须额外买曲目。"),
    source("ACH", "Steam 合集游戏官方成就表",
           "https://steamcommunity.com/achievements/3500390",
           "区分初代、续作、第三作故事和标准、Mega、Giga卡收集，以及各版本本体反馈记录。",
           "成就用作佐证，不要求完成或联网。"),
]


GROUPS = [
    ("不同小镇先去哪", "在各代单人地图决定先停的地点", [
        ("回音镇哪边", "初代回音镇，小学和瞭望台都能去。你会先往哪边？",
         [("去小学，看看昴的同学", "o"), ("去瞭望台，看看镇外的天", "w")], "ONEMAP"),
        ("二代雪地", "2代到了雪山度假区。你想进旅店转转，还是沿滑雪区继续走？",
         [("进旅店，把里面看一圈", "w"), ("沿滑雪区往前，早点到下一处", "q")], "SECONDMAP"),
        ("三代科学社", "3代在学校还有点时间。你去看科学社，还是沿着上次记住的路线出门？",
         [("去科学社看看有什么新东西", "w"), ("沿上次的路线继续把事情办完", "q")], "PLAY"),
    ]),
    ("调节赶路节奏", "在本合集的单人设置里调整现在的节奏", [
        ("小镇跑速", "刚进回音镇，合集里的加快跑步目前关着。你要打开吗？",
         [("先开，方便在不同地点来回跑", "pace_flexible"), ("先关着，走慢一点认清各处", "w")], "STORE"),
        ("二代路上杂战", "2代已经认熟一条电波路了。再走那段时，你怎么设遇敌频率？",
         [("调低，留时间去看前面的剧情", "s"), ("维持平时的频率，顺路试卡", "t")], "STORE"),
        ("三代战后恢复", "重玩3代，今晚想连续玩几段。你打算开启战后回满HP吗？",
         [("开启，少几次停顿，接着玩故事", "pace_flexible"), ("维持旧规则，沿用自己的资源安排", "y")], "FAQ"),
    ]),
    ("牌组下一步", "针对各作已验证的真实卡片菜单取舍", [
        ("初代常用卡", "初代资料夹能挑六张常用卡。拿到新卡时，你准备把哪类留在常用栏？",
         [("留一张一直用得顺的", "y"), ("换上刚到手的新卡，看看表现", "i")], "FAV"),
        ("二代最佳连招", "2代已经登记一套最佳连招。你会去找电影院附近的大师做成传奇卡吗？",
         [("做一张，亲手试试这套连招变成卡之后的感觉", "b"), ("先留着记录，沿用顺手的牌组", "y")], "PLAY"),
        ("三代最终牌组", "3代现在能进入终极形态并换成配好的牌组。你会怎么选？",
         [("现在切换，试试系统给的卡组", "i"), ("先留用自己组的牌", "y")], "PLAY"),
    ]),
    ("遇到小游戏或委托", "决定先回应眼前的事还是走下一段", [
        ("初代音乐会", "初代响美空的故事到音乐会了。你想先赶到瞭望台，还是沿途多聊几句？",
         [("先去瞭望台，想看演出时的她", "s"), ("沿路找人聊几句，看看大家怎么看这场演出", "o")], "FIRSTMAP"),
        ("二代找壁纸", "2代有空回之前的区域。你想找没拿过的壁纸，还是接着看主线？",
         [("找壁纸，想看看还能换哪些画面", "a"), ("推主线，等走完这一段再回来", "q")], "PLAY"),
        ("三代WAZA委托", "3代在WAZA总部遇到新的帮助委托。你会先听下去吗？",
         [("先听他遇到什么事", "r"), ("记住是谁，先办手头的主线", "q")], "PLAY"),
    ]),
    ("在同一台屏幕上", "根据实际游戏画面选择布局或美术呈现", [
        ("旧双屏", "合集能调整原来那两块屏幕的摆法。你会怎么放？",
         [("上下摆，保留掌机的比例感", "a"), ("左右摆，利用现在的宽屏", "creative_edit_trial")], "STORE"),
        ("相机看巷子", "走在电波路上，PC版可以挪动视角。你会停下来看看侧边的小路吗？",
         [("会，想知道路旁有没有别的发现", "w"), ("先跟着现有视角走，有需要再挪", "pace_flexible")], "PLAY"),
        ("画面多细", "合集的高画质滤镜能切换。你会留下哪种画面？",
         [("开滤镜，想看更顺滑的线条", "a"), ("关滤镜，留当年那种像素边缘", "s")], "FAQ"),
    ]),
    ("额外卡与搭配", "在游戏内领取或保留已经调好的卡牌", [
        ("初代活动牌", "初代卡盒里有以前活动发过的额外卡。你什么时候动它？",
         [("先领一张，在普通关卡试手", "i"), ("先用流程里拿到的卡，玩到想换再领", "pace_flexible")], "PLAY"),
        ("二代雪团", "2代拿到能把路障卷进来的雪球卡。下一场你会放进牌组吗？",
         [("放进去，想看看有没有机会卷满", "p"), ("继续用熟悉的卡，先把流程走下去", "q")], "PLAY"),
        ("三代银河组合", "3代刚发现几张卡可以合成银河组合。接下来你会怎么处理牌组？",
         [("把需要的几张都编进资料夹，下场试试", "b"), ("先保留现在的牌组，之后再考虑", "y")], "PLAY"),
    ]),
    ("打开哪个档", "按所选的正式作品和存档决定继续方向", [
        ("初代选星力", "初代三个版本都在菜单。飞马、狮子和天龙，你会先打开哪版？",
         [("飞马，想试试冰的那套能力", "t"), ("狮子，想看看火系的亮红造型", "a"),
          ("天龙，想换一种平常没试过的星力", "i")], "ONE"),
        ("二代存档选法", "2代的战狂×恐龙还没开过。你想试一个新档，还是继续战狂×忍者？",
         [("开新档，看看恐龙型态是什么手感", "i"), ("继续原来的档，把这条故事走完", "q")], "TWO"),
        ("三代双版", "三代已经通了一版，另一版还在菜单里。你会点哪一个？",
         [("开另一版，看看另一种终极造型", "a"), ("回通关档，把没收齐的卡慢慢补上", "c")], "THREE"),
    ]),
    ("快下线了", "用明晰的收尾选择让玩家决定今天停在哪里", [
        ("一代资料和学校", "初代准备收工。还有几分钟，你想拿来翻常用卡，还是再绕回小学？",
         [("整理常用卡，下次直接开打", "y"), ("回小学看看，留在镇上结束", "h")], "ONEMAP"),
        ("二代邮件和卡片", "在2代，故事邮件和新卡都到了。下线前你先看哪个？",
         [("看邮件，先弄清是谁写来的", "s"), ("看卡，把想试的放进资料夹", "b")], "TWOME"),
        ("三代小游戏", "3代有几类标准卡还没收完，商场也有NPC的请求。今晚收尾做什么？",
         [("再找一张缺的标准卡", "c"), ("去听听委托，帮附近的人办件小事", "r")], "PLAY"),
    ]),
    ("一段剧情留下什么", "回想人物关系、场景气氛或完成感", [
        ("瞭望台第一次相遇", "初代昴在瞭望台遇见沃洛克。你记得更深的是什么？",
         [("一个人看着天空的安静", "h"), ("陌生伙伴突然闯进他的生活", "s")], "ONEMAP"),
        ("二代电影院开头", "2代电影院剧情开场，你更记得哪一部分？",
         [("刚进影院，好奇这地方会发生什么", "w"), ("日常一下变成新的事件，故事忽然快了起来", "s")], "PLAY"),
        ("三代火箭", "回想3代的火箭段落，你更喜欢回想哪一刻？",
         [("到火箭跟前就想看看里面", "w"), ("跟着昴把这一连串事情理出头绪", "p")], "PLAY"),
    ]),
    ("角色变化", "回顾角色的连结、能力与造型", [
        ("初代卫星试炼", "回想初代见到卫星管理者，最有意思的是什么？",
         [("试炼结束，总算拿到星力", "g"), ("第一次看到洛克人变成星力造型", "a")], "ONE"),
        ("二代角色与邮件", "回想2代人物关系页和邮件。你是怎么记住队伍里这些人的？",
         [("看他们留下的邮件，记住每人的说话方式", "s"), ("在关系页看谁和昴结成了羁绊", "o")], "TWOME"),
        ("三代终极衣装", "你走到3代的终极变身之后，什么最想再体验？",
         [("黑色王牌或红色鬼牌变出来的样子", "a"), ("切换后那套卡组，想再试试手里有什么", "b")], "THREE"),
    ]),
    ("收集反馈", "回顾只在本体里能积攒的类别与档案", [
        ("初代卡片介绍", "初代拿到新卡后，看图还是看说明更容易记住它？",
         [("看卡面，先记住画面", "a"), ("看说明，记住这张放进牌组能做什么", "b")], "FAV"),
        ("二代壁纸拍子", "回想2代收壁纸，你比较享受哪一环？",
         [("喜欢的画面能在自己的个人页里留着", "a"), ("逛过的地方经常能捡到没见过的东西", "w")], "PLAY"),
        ("三代成就记录", "3代落袋的是一张新标准卡，还有一个收集进度。你这时最开心哪件事？",
         [("牌库又少一格空白", "c"), ("可以带着它换出不同的搭配", "b")], "ACH"),
    ]),
    ("艺廊与音乐回忆", "回顾本合集接口和保存下来的对象", [
        ("看图集的两种方式", "合集艺廊里有角色设定画，也有战斗卡图。哪一类更让你停下来？",
         [("设定画，想看看角色在定稿前长什么样", "a"), ("卡牌图，想找全以前用过的那几张", "c")], "ART"),
        ("老曲和新编", "重听同一首流星曲子，原版和重编版，哪套更想留下当配乐？",
         [("原版，听前奏就想起以前那一段", "s"), ("重编版，熟悉的旋律多出新的细节", "a")], "STORE"),
        ("三维和小镇", "合集里走小镇是像素画，进对战就变三维视角。你比较惦记哪种画面？",
         [("小镇俯视的像素画，愿意慢慢在里面走", "w"), ("三维卡牌画面，能清楚看到动作和节奏", "t")], "TRAILER"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'STARFORCES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'STARFORCE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只用已实装游戏内故事、卡牌等虚构内容；按合集现有菜单，不依赖预购待机角色、旧DS配件、其它合集或在线配对。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="starforcepcsteam", title="流星ROCKMAN 完美合集", game_ids=["steam-3500390"],
    scope="2026 年正式 Windows Steam 本体；初代飞马、狮子、天龙，2代战狂×忍者、战狂×恐龙，3代黑色王牌、红色鬼牌；以单机和内置艺廊为主要题材。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "用Steam简中官方标题和角色用语，星河昴的昴为卯字底。",
        "围绕电波世界、按代变化、三维画面及重编曲，不移植EXE角色与芯片题。",
    ],
    modes=[dict(id='default', label="流星ROCKMAN 完美合集 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
