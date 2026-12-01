from question_authoring import SIGNALS, pack


PREFIX = "LEGOHZ"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中游戏页及标准版说明", "https://store.steampowered.com/app/2428810/LEGO_Horizon_Adventures/?l=schinese", "official_store", "埃洛伊、瓦尔、蒂尔莎、艾伦德、母之心、独玩/同屏、公告板、重玩、长颈兽和大坩埚。", "同一 Windows 标准版；紧邻豪华版说明用于排除追加装束"),
    reference("PS", "PlayStation PC 官方产品与常见问题", "https://www.playstation.com/en-us/games/lego-horizon-adventures/", "official_documentation", "本体 PC、两个玩家、可玩角色、母之心、积木森林和服装。", "Windows 正式版和共通玩法"),
    reference("HANDS", "PlayStation Blog 编辑亲历上手记录", "https://blog.playstation.com/2024/06/12/lego-horizon-adventures-hands-on-report/", "firsthand_gameplay", "母之心树的全队和专属升级、同屏、过山车屋顶、院子颜色、宝箱岔路、小狗屋与帆船积木。", "只采用仍在正式本体保留的界面与物件"),
    reference("DEV", "Guerrilla 制作手记", "https://blog.playstation.com/2024/11/11/how-lego-horizon-adventures-was-built-with-real-lego-bricks-out-nov-14/", "official_documentation", "真实 LEGO 积木原型与定格动画风、对话中的动物服装、合作和母之心自由装扮。", "正式版设计解释"),
    reference("PC", "Epic PC 实玩指南与正式外观、成长", "https://store.epicgames.com/news/lego-horizon-adventures-guide-unlocking-characters-and-customization-brick-by-brick?lang=en-US", "firsthand_gameplay", "角色解锁顺序、成长、金色积木、商店外观、主题屋顶等分项。", "同一 PC 游戏相关玩法"),
    reference("ZH", "简中 PC 序章和母之心实玩", "https://www.3dmgame.com/gl/3952926_2.html", "firsthand_gameplay", "序幕教学、到达母之心、天赋页及金色积木。", "本体初期流程"),
    reference("ACH", "Steam 简中官方成就", "https://steamcommunity.com/achievements/2428810?l=schinese", "official_documentation", "金色积木、图鉴收集、屋顶庭院、75 装束、满级角色与完成序章。", "标准版"),
    reference("DESIGN", "Guerrilla 与 Studio Gobo 项目开发者 GDC 界面", "https://media.gdcvault.com/gdc2025/Slides/Francis_Chris_SticktoIt.pdf#page=47", "official_documentation", "社区工作、角色进度、母树升级标识。", "同作最终设计展示"),
    reference("BUILD", "Steam 公开版 Windows 运行配置", "https://steamdb.info/app/2428810/depots/", "community_reference", "默认公版 17118306，2025-02-06 应用。", "实际 Windows 分发"),
]


SLOTS = [
    ("进母之心之后", "剧情刚回村、公告板和雪山进程的不同下一步。", [
        ("埃洛伊进了母之心，你先去哪儿？", "STORE ZH",
         [("跟着主线去找下一个入口", "q"), ("在村里转一圈，看看能改哪块", "w")]),
        ("母之心的公告板有新委托，你现在看吗？", "STORE DESIGN",
         [("看一眼，挑件顺路能做的事", "q"), ("先推进主线，回来再看委托", "s")]),
        ("开到雪山那一章，你先换场景还是留村里？", "STORE PC",
         [("进雪山，想看新地方", "w"), ("先把村里想换的装饰弄好", "a")]),
    ]),
    ("屋顶和庭院", "每道问不同建筑部位及预算。", [
        ("攒到够花的积木币，你先换屋顶还是庭院？", "HANDS PC",
         [("换屋顶，想从外面一眼认出它", "a"), ("改庭院，常路过的那块先弄好", "h")]),
        ("屋顶能摆长颈兽，也有游乐园款。你挑哪个？", "PC HANDS",
         [("长颈兽，配原来的地平线村子", "r"), ("游乐园，想给母之心换个样子", "i")]),
        ("屋顶已经挑好，现在改小屋颜色吗？", "HANDS STORE",
         [("改，让屋顶和小屋配成一套", "a"), ("保留原色，先玩下一关", "q")]),
    ]),
    ("去衣柜前后", "换色和服装来自标准版，区分熟悉穿着与角色滑稽情境。", [
        ("刚能挑装束，你给埃洛伊换一套吗？", "STORE DEV",
         [("换，看看对话会有多好笑", "i"), ("留原来的样子，看着更像埃洛伊", "r")]),
        ("鸡装和胡萝卜装都能买，你会挑哪个？", "PC DEV",
         [("鸡装，想看它在村里跑的样子", "a"), ("胡萝卜装，跟村子的反差大", "i")]),
        ("金色埃洛伊还买不起，你要先攒吗？", "PC ACH",
         [("攒一攒，想等金色那套", "c"), ("先选眼下买得起的装束", "a")]),
    ]),
    ("角色成长", "不同可选队员与升级分配。 ", [
        ("能用瓦尔以后，你下关选谁？", "PC STORE",
         [("换瓦尔，想试新的角色手感", "i"), ("用埃洛伊，把刚学的玩熟", "t")]),
        ("打开母之心的升级页，你先看哪项？", "HANDS PC DESIGN",
         [("看几个人都能用的升级", "y"), ("先看常用角色那一页", "g")]),
        ("蒂尔莎和艾伦德都开了，你选谁体验下一关？", "PC STORE",
         [("蒂尔莎，想用长老玩一回", "r"), ("艾伦德，想比较另一种手感", "f")]),
    ]),
    ("岔路和积木", "普通关早期可见的非战斗互动。", [
        ("主路旁边露出一个宝箱。你现在过去吗？", "HANDS",
         [("去看看，免得下一段把它忘了", "w"), ("直接往前，想接着看这段剧情", "q")]),
        ("岔路有堆能拼的积木，你会停一下吗？", "HANDS",
         [("停，想看看这堆最后拼成什么", "i"), ("先往前，继续看埃洛伊的故事", "s")]),
        ("前面是主路，边上还能捡积木币。你怎么走？", "HANDS STORE",
         [("多绕两步，把看得到的积木币拿了", "c"), ("顺主路走，先把这节玩完", "q")]),
    ]),
    ("解锁后去哪儿", "一锚主题与关卡资源，其他早期后挪均可。", [
        ("捡到第一块金色积木，你先做什么？", "ACH ZH",
         [("回村看看解锁了哪一块地方", "g"), ("直接再开一关，接着攒新的", "c")]),
        ("村里新装饰开了，手头积木币只够一件。你挑哪种？", "PC STORE",
         [("挑能和现有摆设搭在一起的", "a"), ("先拿一件完全不同的，试试看", "i")]),
        ("发现大坩埚入口，你这趟继续走吗？", "STORE PC",
         [("进去，看里面的积木是怎么拼的", "w"), ("先回村把手里的事办完", "q")]),
    ]),
    ("单人和同屏", "两条完全可单人答的初期替代，加一条可选同屏。", [
        ("刚多出一个可用角色，下关你怎么选？", "STORE PC",
         [("继续拿自己刚玩熟的那位", "t"), ("换一个已解锁的人，换换手感", "i")]),
        ("回母之心时，你想把谁升得更高一点？", "PC ACH",
         [("先集中升自己最常用的", "g"), ("让几个已解锁的人轮流升级", "y")]),
        ("同屏接上手柄后，你们怎么挑角色？", "HANDS PS STORE",
         [("各挑一个自己已经会玩的", "t"), ("我试新角色，搭档拿自己熟的", "o")]),
    ]),
    ("先收集还是开关", "不同目标可以互换；高进度重玩非强制。", [
        ("还缺几块金色积木，你先做哪件事？", "STORE PC ACH",
         [("去推下一关拿新的", "q"), ("翻村里公告板，挑能交的委托", "c")]),
        ("屋顶和装饰都有新条目，你先打开哪边？", "PC ACH",
         [("屋顶页，先把整排房子搭好", "y"), ("装饰页，选几件有意思的小东西", "a")]),
        ("改造后的旧关能重玩，你这次去吗？", "STORE PS",
         [("去，看看熟关里改了什么", "p"), ("先继续过没玩到的故事段", "s")]),
    ]),
    ("积木画面的第一印象", "早期密林、宝箱和长颈兽亲历各异。", [
        ("想到序章的密林，你先记得什么？", "STORE DEV ZH",
         [("树冠和山崖也都是积木搭出来的", "a"), ("埃洛伊一进故事就忙起来了", "s")]),
        ("第一次拼出漂在水上的小船时，什么最有趣？", "HANDS DEV",
         [("看一地散件几下拼成形", "f"), ("没想到岔路上还藏着这种小东西", "w")]),
        ("爬过长颈兽后，什么印象更深？", "STORE PS",
         [("近看积木机器比想象中大", "a"), ("到顶后能看见一路走来的风景", "w")]),
    ]),
    ("母之心回忆", "村里颜色、居民穿搭及空地解锁。", [
        ("第一次给母之心的屋子换过颜色，你看重哪点？", "HANDS DEV",
         [("新颜色跟旁边几间屋子合得来", "a"), ("走回村时能认出这是我改过的", "h")]),
        ("看到村民换上新装束，你更喜欢哪种感觉？", "HANDS STORE DEV",
         [("熟面孔突然换了个很滑稽的造型", "i"), ("每个人的穿着可以有点共同主题", "a")]),
        ("母之心陆续能摆更多东西，你最先在意哪一处？", "STORE PC",
         [("又多开了几片地方能自己改", "g"), ("村子越来越像有人日常住着", "h")]),
    ]),
    ("剧情与声音", "同一本体亲历，不需要操作过多人联机。", [
        ("埃洛伊在这作说起自己的过去，你记住哪一面？", "STORE DEV",
         [("她对身世和伙伴的那点认真", "s"), ("积木人物讲正事时的表情", "a")]),
        ("用奇怪装束进过过场，你觉得哪里好笑？", "DEV",
         [("人穿着怪衣服还在认真说话", "a"), ("同一句话听起来像换了个故事", "i")]),
        ("想起瓦尔刚加入，你更愿意聊哪一段？", "HANDS PC",
         [("他跟埃洛伊一起办事时的互动", "o"), ("换成他以后手感不一样的地方", "f")]),
    ]),
    ("想再回来做什么", "普通关的资源和剧情，还有可选后续。", [
        ("刚过一节又回到母之心，你最想接着做什么？", "STORE ACH",
         [("去下一关，看看埃洛伊的下一段", "s"), ("在村里花掉一路攒的积木币", "y")]),
        ("重玩改造关卡后，你多记住了什么？", "STORE PS",
         [("发现同一关还能看到新东西", "w"), ("可以比较前后两次玩得顺不顺", "t")]),
        ("后来收了一柜子装束，你还会怎样挑？", "PC ACH",
         [("挑还没买过的主题往下补", "c"), ("穿回那套最像自己这趟故事的", "r")]),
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
            'interpretation_boundary': "仅本体的母之心、角色、关卡、装扮和社区委托。同屏双人是本体可选玩法，每槽仍可单人完成。数字豪华装束不纳入。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.lego-horizon-adventures", "LEGO 地平线大冒险", ["steam-2428810"],
    "Guerrilla、Studio Gobo 和 PlayStation Publishing 的《LEGO® 地平线大冒险》Steam Windows 本体，2024-11-14 上线，公开构建 17118306。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 简中名 LEGO® 地平线大冒险，官方角色名埃洛伊、瓦尔、蒂尔莎和艾伦德，中心村落母之心。",
           "饰品与玩法来自标准版内置内容，核对数字豪华升级 App 2971640，未使用其中贝纳克族、合金埃洛伊、瑞奇、蕾薇特或麻布仔等追加装束。",
           "少量题只在已玩过角色、本地双人、大坩埚、长颈兽或重玩后答；每槽有普通单人早期分支。",),
)]
