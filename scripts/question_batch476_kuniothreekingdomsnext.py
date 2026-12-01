from question_authoring import SIGNALS, pack


PREFIX = "KUNIO476"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "Arc System Works 正式简中 Steam 页", "https://store.steampowered.com/app/2881520/?l=schinese", "official_store", "Steam Windows、正式续篇、赤兔马、技能、100 多个出演角色。", "区分上一部，限本作。"),
    reference("version", "Steam 公共 Windows 版本", "https://steamdb.info/app/2881520/depots/", "community_reference", "当前 public Build 16149490。", "不把实体合辑作为本应用。"),
    reference("release", "ARC SYSTEM WORKS 亚洲发行公告", "https://arcsystemworks.asia/bbs/board.php?bo_table=notice_zh&page=17&wr_id=480", "official_documentation", "2024-11-07 亚洲上市、简中版本及作品卖点。", "Steam 日期因时区页面显示可能为 11 月 6 日。"),
    reference("sys", "ARC SYSTEM WORKS 简中系统页", "https://www.kuniokun.jp/3594saga2/zh-hans/system/", "official_documentation", "乘赤兔马跑图、配件进化、隐藏支线可拓宽战友名册、装备附效、学习和属性重置。", "不使用现实交通、格斗或行动步骤。"),
    reference("story", "ARC SYSTEM WORKS 简中六章故事", "https://www.kuniokun.jp/3594saga2/zh-hans/story/", "official_documentation", "公安、益州、荆州、南蛮、街亭和五丈原的章节背景。", "官设架空故事，不当作史料。"),
    reference("chara", "ARC SYSTEM WORKS 简中人物介绍", "https://www.kuniokun.jp/3594saga2/zh-hans/character/", "official_documentation", "国夫饰关羽、豪田饰刘备、五代饰张飞、美佐子饰诸葛亮、阿力饰孙权、山田饰曹操。", "复核游戏里演员的名字。"),
    reference("early", "ARC SYSTEM WORKS 亚洲第一和第二章简述", "https://www.arcsystemworks.asia/bbs/board.php?bo_table=notice_zh&wr_id=468", "official_documentation", "第一章的公安、长沙遇黄忠等，以及第二章益州故事。", "只问阅读场景与行动顺序。"),
    reference("late", "ARC SYSTEM WORKS 亚洲后段剧情简述", "https://www.arcsystemworks.asia/bbs/board.php?bo_table=notice_zh&page=16&wr_id=474", "official_documentation", "第三章荆州到南蛮以及刘备、鲁肃和孙权的架空剧情。", "不推导真实历史结论。"),
    reference("interview", "制作人西村、吉田和菊池讲解", "https://www.3dmgame.com/original/3744774.html", "official_documentation", "三位制作组成员确认技能树、难度分歧、多周目、战友名册从零增加，赤兔马火焰轮。", "只取制作人直接回答的实装内容。"),
    reference("horse", "官方截图：赤兔马在林间", "https://www.kuniokun.jp/3594saga2/assets/img/system/sc/system_ss01.png", "official_documentation", "关羽骑着摩托车出现在古代景观，地图 HUD 上有对应图标。", "只取游戏移动和外观。"),
    reference("gear", "官方截图：地上的装备", "https://www.kuniokun.jp/3594saga2/assets/img/system/sc/system_ss05.png", "official_documentation", "地图上新掉落的不同外观装备。", "不凭颜色判断数值。"),
    reference("skill", "官方截图：技能资料与学习", "https://www.kuniokun.jp/3594saga2/assets/img/system/sc/system_ss06.png", "official_documentation", "技能树的学习弹窗、技能点数和动画预览。", "动作不当成现实练法。"),
    reference("stat", "官方截图：分配素质点数", "https://www.kuniokun.jp/3594saga2/assets/img/system/sc/system_ss07.png", "official_documentation", "分配素质点数面板，智力、运气等数值栏与确认按钮。", "只问游戏内点数和加点偏好。"),
    reference("bun", "Steam 官方画面：包子商人", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2881520/ss_005eb39b3a4168a9e7a146e4c3ec80ce7784755e.1920x1080.jpg", "official_documentation", "肉包、饱满肉包、巨大肉包、金黄肉包价格与手头个数。", "不把价格和增益处理为现实。"),
    reference("mate", "Steam 官方画面：马超对白", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2881520/ss_82cee540f627d6a53910270d5511e93d0610e4d7.1920x1080.jpg", "official_documentation", "马超对白、人物近景和跳过按钮。", "避免抄录游戏对白。"),
    reference("scene", "Steam 官方画面：山道的赤兔马", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2881520/ss_518870311988a4cd7cbb97201e0ec720014010f0.1920x1080.jpg", "official_documentation", "山道画面出现自行设计的赤兔马及区域方向图标。", "不提具体车辆配方。"),
]


SLOTS = [
    ("骑车还是慢慢逛", "用专属赤兔马和两个地域的轻快或慢步来测选择。", [
        ("初次见到赤兔马可以骑，前面是地图出口。你想怎么走？", "sys horse",
         [("骑上去，看看下一张地图", "f"), ("先步行看看这一段路", "w")]),
        ("头一回到公安休息，你会怎么逛？", "story early sys",
         [("先看看附近能不能接支线", "o"), ("先跟着第一章往荆州走", "g")]),
        ("山道上赤兔马图标已经亮了。路边景色也很新鲜，你怎么走？", "sys scene",
         [("切换到赤兔马，让这一程快一点", "g"), ("慢点走，看看山道两旁", "a")]),
    ]),
    ("给赤兔马换零件", "具体区分数值、熟悉手感、审美与解锁。", [
        ("拿到赤兔马的第一件专用配件，你会怎么处理？", "sys",
         [("装上看看样子变了多少", "i"), ("先留着，攒几件一起配", "b")]),
        ("已经能用赤兔马赶路，你现在最想试什么？", "sys horse",
         [("先骑熟现在这辆车", "t"), ("再找件配件，看看还能变成什么样", "c")]),
        ("火焰轮已经解锁，你在换形态的菜单里怎么选？", "sys interview",
         [("试试火焰轮的样子", "a"), ("继续骑原来的摩托", "t")]),
    ]),
    ("开支线时的取舍", "比较拓宽名册或看接下来的三国故事。", [
        ("离开公安前发现一处支线。你会怎么安排？", "sys early",
         [("先做掉，看看和谁有关", "o"), ("先继续正篇，回来再看", "g")]),
        ("战友名单一开始还是空的。你会怎么开始？", "sys interview",
         [("沿路看看哪些支线可以开", "w"), ("先跟关羽走主线，遇到再做", "q")]),
        ("知道有别国角色也能加入战友名单后，你接下来想玩哪块？", "sys interview",
         [("抽空多做几条人物支线", "c"), ("接着看孙权、曹操各走哪条线", "s")]),
    ]),
    ("技能树里先投哪边", "使用技能预览、前置和点数，不要求实战操作。", [
        ("技能树里想学的那项还有前置，手上只有刚升来的点数。怎么用？", "sys skill",
         [("先点一格前置，往下慢慢开", "g"), ("先试试已经能学的节点", "i")]),
        ("技能资料弹出一段小预览。你会先看什么？", "sys skill",
         [("看完演示再决定要不要学", "p"), ("先记下点数，去比较另一个节点", "y")]),
        ("本来想学的节点要的点数更多，现在还能开一个旁边的节点。你怎么选？", "sys skill",
         [("把点留给早就想开的那项", "q"), ("先开旁边那个，试个新东西", "i")]),
    ]),
    ("分配关羽的素质", "在明确点数面板中选专精、均衡或保留现有目标。", [
        ("第一次到分配素质页，智力和运气都能加。你打算怎么投？", "sys stat",
         [("先选一项加几格，看看感觉", "i"), ("把点分一点给两项", "y")]),
        ("做完一段剧情又能加点。你会怎么处理这次点数？", "sys stat",
         [("接着加之前挑中的一项", "t"), ("补一补一直很低的那栏", "y")]),
        ("拿到能重置点数的道具，你会怎么用？", "sys stat",
         [("试一回跟原来不同的分配", "i"), ("先留在包里，继续现在这一套", "b")]),
    ]),
    ("路过店铺和新装备", "用真菜单考察小额购买、审阅与准备。", [
        ("经过包子店，手头的钱能买大包子，也够买几个小的。你会怎么买？", "bun",
         [("买几个小的，手里留几份", "y"), ("买一个大的，想着下次再来", "f")]),
        ("店里第一次看见金黄肉包，钱够付但手上还有别的包子。你会怎么做？", "bun",
         [("买一个，尝尝店里最贵那款", "c"), ("先留着钱，把已有的用完", "y")]),
        ("路上发现一件新装备，装备页上还能看到附加效果。你怎么换？", "gear sys",
         [("先对比效果，再决定", "p"), ("先换上去，走一段看看", "i")]),
    ]),
    ("故事走到哪一边", "在游戏现有地点上选择主剧情和选做地图内容。", [
        ("第一章从公安出发，你更想先玩到哪段？", "early story sys",
         [("去长沙，看看谁来演黄忠", "s"), ("先沿途找找还有哪些支线", "w")]),
        ("益州的使者出场了。这一章你会先看哪边？", "story early sys",
         [("跟着使者，看故事扭向哪里", "s"), ("先把地图上想做的支线清一清", "q")]),
        ("快到南蛮地区时，你更想做什么？", "story sys",
         [("先去看没见过的丛林景色", "a"), ("顺着剧情去认识孟获这些人", "o")]),
    ]),
    ("看戏的方式", "让角色对白与换线剧情在实际跳过和回玩功能中二选一。", [
        ("马超的立绘弹出来，界面上已经能跳过。你会怎么做？", "mate",
         [("让他说完，看看他的语气", "o"), ("这段看过就跳掉，接着玩", "g")]),
        ("第二次回到第一章时，你打算先做什么？", "early story interview sys",
         [("再看一遍公安开场", "s"), ("补以前漏掉的地图支线", "c")]),
        ("一周目结束，下次能走更难的分歧路线。你会先安排什么？", "interview sys",
         [("重开走另一条线，看哪里不同", "w"), ("先把自己喜欢的赤兔马配出来", "b")]),
    ]),
    ("记住哪张脸", "以实际角色合演审视印象与人情。", [
        ("想起开场关羽，你先记得什么？", "chara horse",
         [("国夫扮起关羽，脸还是那张脸", "r"), ("骑着摩托的关羽跑过古代地图", "h")]),
        ("第一章黄忠出场，留给你印象最深的是哪点？", "early chara",
         [("原来是虎一来演黄忠", "r"), ("他后来加入刘备一行", "o")]),
        ("遇到马超时，你先被哪一部分吸引了？", "chara mate",
         [("近景一出，紫发造型很显眼", "a"), ("说话还是那副自信的样子", "o")]),
    ]),
    ("哪次换东西记得清楚", "回顾实际做过的试配件、逐级学习和选道具。", [
        ("回想第一次改赤兔马，哪部分更有意思？", "sys horse",
         [("小小的零件换完，外观立刻变了", "a"), ("先攒几种零件再一件件试", "b")]),
        ("想起技能树，你记住的是什么？", "sys skill",
         [("前置和点数终于够了", "g"), ("先看一段演示再点学习", "p")]),
        ("回忆包子店那一页，哪部分更好玩？", "bun",
         [("普通包子到金黄包子的差别", "c"), ("前面还有路，得算自己要带几份", "y")]),
    ]),
    ("记住哪个地方", "提供无需多周目的正篇地图、UI和剧情记忆。", [
        ("公安刚开始那段，你更容易记得什么？", "early story",
         [("一开头就是刘备的人在这里歇脚", "o"), ("从这儿出发，接着走去荆州", "w")]),
        ("到了南蛮，你先想起哪部分？", "story chara",
         [("和前面地方很不同的丛林", "a"), ("孟获、祝融夫人出场的那几段", "s")]),
        ("回想正篇快结束的时候，还有哪部分留在脑子里？", "story late",
         [("到了五丈原，还有新的怪事", "s"), ("长安留下的疑问最后才解开", "p")]),
    ]),
    ("回想热血式改编", "用早期和后续各自已能体验的笑点、收藏和角色回应。", [
        ("回想《乱世风云》的开头，哪种改编更合你口味？", "store chara horse",
         [("原来的校园角色来演关羽", "r"), ("赤兔马改成了一辆摩托", "h")]),
        ("你做过的地图支线里，哪部分更让你愿意继续找？", "sys interview",
         [("慢慢添进更多战友", "c"), ("为了人物多看几段小故事", "o")]),
        ("如果有人问你最想重看哪段架空剧情，你会选哪段？", "story late early",
         [("公安一开场，三国故事让老熟人重演", "r"), ("荆州之后，孙权和刘备关系说变就变", "s")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "情境只用于虚构地图、车的游戏菜单、商店、点数与漫画表演。人物相关选项只问玩家关注或游玩节奏。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.river-city-three-kingdoms-next", "热血三国志 乱世风云", ["steam-2881520"],
    "ARC SYSTEM WORKS 的独立续篇《热血三国志 乱世风云》Steam Windows App 2881520（公开 Build 16149490；亚洲 2024-11-07 发售），只有简中本作正式内容。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("从赤壁之后的公安开场、赤兔马、分支和技能树均可作单人早期替换。",
           "本作是上一部《热血三国志》的独立续篇，2026 年中文实体合辑与两作旧存档继承均不在问题范围。",),
)]
