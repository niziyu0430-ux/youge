from question_authoring import SIGNALS, pack


PREFIX = "FATE478"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "官方简中 Steam 版", "https://store.steampowered.com/app/3218600/Game_of_Fate_2_A_Centurys_Promise/?l=schinese", "official_store", "Windows 正篇，架空 1925/1935，第一人称影像、塔罗、分支和多结局。", "不使用旧作、Demo 或实体活动。"),
    reference("version", "正式 PC 默认分支", "https://steamdb.info/app/3218600/depots/", "community_reference", "Build 21065575、Windows、正式应用号。", "不使用测试和移动版。"),
    reference("first", "Steam PC 先期逐节点实机", "https://steamcommunity.com/sharedfiles/filedetails/?id=3408194871&l=schinese", "firsthand_gameplay", "第一章开场扯线、老板娘、方小姐的道歉、方宅及通讯对话。", "链接同指南第一章段，选项按简中原词简化。"),
    reference("early", "Steam PC 实机第一至三章", "https://steamcommunity.com/sharedfiles/filedetails/?id=3408194871&l=schinese", "firsthand_gameplay", "第二章火锅、买花、卖书和还钱包、银元与通讯选择；第三章重逢、百乐门和陈真借款。", "不照搬动作、危险场景或结局攻略。"),
    reference("middle", "Steam PC 实机第四至六章", "https://steamcommunity.com/sharedfiles/filedetails/?id=3408194871&l=schinese", "firsthand_gameplay", "到访报馆、午饭前的三分支、顾欣凡的歌、最后一块豆腐、方小姐的地瓜。", "只取日常对白。"),
    reference("ach", "Steam 官方 PC 成就", "https://steamcommunity.com/achievements/3218600", "official_documentation", "单双章进度及结局等已实装的奖励。", "只问经历，不推算结局条件。"),
    reference("play", "PC 全流程及书稿录像", "https://www.youtube.com/watch?v=DnouNi_wzBA", "firsthand_gameplay", "录制本作公开 PC 各章、书稿和多结局内容。", "采用对应正式版内容。"),
    reference("trace", "PC 实机全探索与书稿列表", "https://www.bilibili.com/video/BV1zbc6euEWV/", "firsthand_gameplay", "八份角色书稿、顾欣凡等人的完整结局和历史轨迹界面。", "不要求先看到所有结局。"),
    reference("paths", "PC 实机章节回看与通讯", "https://www.bilibili.com/video/BV1SHwRePEVu/", "firsthand_gameplay", "按章节补图、书稿页、超时空通讯历史轨迹和回看选择。", "不用贝塔内容。"),
    reference("cards", "制作组 Steam 新增火焰卡公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1794102528200669", "official_documentation", "正式 PC 内有塔罗和火焰卡收集。", "实体置换活动不纳入。"),
]


SLOTS = [
    ("第一次见面怎么说", "从实际分支选择来区分谨慎、信任或好奇。", [
        ("酒楼老板娘很像你认得的人。你会直接叫名字吗？", "first early",
         [("开口问是不是程琳蔷", "p"), ("先不说，看她接下来怎么开口", "o")]),
        ("方芷莲问起你的来历。你会怎么回答？", "first early",
         [("说我从未来来", "r"), ("先说我失忆了", "i")]),
        ("方芷莲追问那台通讯器的事。你会怎么答？", "first early",
         [("相信她，说明自己的来历", "o"), ("等摸清楚情况，再告诉她", "p")]),
    ]),
    ("先去找谁", "用真实日常分线区分玩家愿意追的人物。", [
        ("第二章要选下一个去处。你想跟谁走？", "early",
         [("给洋子送回钱包", "o"), ("陪顾欣凡去卖书", "r")]),
        ("第三章可以去见陈真，也能去百乐门。你这次选谁？", "early",
         [("找陈真，听听他近来怎么样", "o"), ("去百乐门，看看顾欣凡的故事", "a")]),
        ("你刚到新晖报馆，有人问你找谁。你怎么答？", "middle",
         [("我来看看洋子", "o"), ("我是来找顾小姐的", "s")]),
    ]),
    ("说话时要不要问下去", "从对话中的真实措辞选想让角色保持的关系。", [
        ("火锅桌上，程老板谈到乱世。你想把话接到哪儿？", "early",
         [("聊聊世道为什么这么难", "s"), ("说说眼下只能靠自己", "r")]),
        ("方芷莲一时很难过。你会怎么开口？", "early",
         [("问她现在还好不好", "o"), ("先陪一会儿，什么也不问", "h")]),
        ("十年后再见方芷莲。她问你为什么回来，你怎么说？", "early store",
         [("我来赴十年之约", "r"), ("我只是想你", "o")]),
    ]),
    ("银元用在哪里", "以实际消费与当时的朋友来区分留着还是分享。", [
        ("卖花的小葵又出现了。手里有银元，你想买多少？", "early",
         [("买一支，余下的钱先留着", "y"), ("花都买了，让她早点收摊", "o")]),
        ("买花时银元不太够，方芷莲愿意出钱。你怎么回？", "early",
         [("接下她递来的钱", "f"), ("先客气一下，看看她怎么说", "r")]),
        ("陈真想借钱，你钱够借出一部分。你怎么定？", "early",
         [("借一半，帮他把眼下的事办了", "o"), ("借一点，给自己多留些", "y")]),
    ]),
    ("等午饭的空当", "用真实动作差分比较人物感受与独立了解信息。", [
        ("在报馆等午饭前，你更想做什么？", "middle",
         [("帮洋子准备午饭", "o"), ("自己翻一翻手边的资料", "p")]),
        ("顾欣凡问你想听什么歌。你这次怎么选？", "middle",
         [("请她唱《送别》", "a"), ("请她自己挑一首", "o")]),
        ("桌上只剩最后一块豆腐了。你会怎么分？", "middle",
         [("把豆腐分成三份", "y"), ("把这块留给洋子", "o")]),
    ]),
    ("在分支页怎么看", "用可见节点与分数对照，测查全或优先推进。", [
        ("第一章过完，流程图上还有一条路发灰。你想先做什么？", "early paths",
         [("回去补一回没选的方向", "c"), ("先继续第二章的故事", "g")]),
        ("这次在第二章陪顾欣凡卖了书。回到流程图时，你会怎么安排？", "early paths",
         [("把送钱包的那条也点开看", "w"), ("留着原来的选择，顺着玩下去", "t")]),
        ("故事线看得见人物好感的提示。你会怎么利用它？", "early",
         [("看看是哪句以后发生变化", "p"), ("继续按刚才的感觉选，留到最后再看", "r")]),
    ]),
    ("继续原来的时间线吗", "从实际早期时空目的与已完成的时间段作取舍。", [
        ("方芷莲说这条时间线还有机会。界面要你选，你会怎么做？", "early store",
         [("改变历史，看看接下来会怎样", "i"), ("顺应原来的结果，看看影片怎么收尾", "s")]),
        ("开头第一回用上时空通讯器，你打算接着看哪边？", "first paths",
         [("先把之后的对话看完", "g"), ("停一停，想想它和刚发生的事有什么关系", "p")]),
        ("走完1925年的一段，接着要去十年后。你会怎么安排？", "store early paths",
         [("直接去1935，看几个人后来怎样", "s"), ("先看看前一章还有没有没走的线", "c")]),
    ]),
    ("点开书稿还是沿正篇走", "据明确菜单名称区分人物兴趣和过程完成。", [
        ("刚知道塔罗牌能补充人物的故事。首章还没玩完，你先去哪边？", "store cards",
         [("先看卡牌页有什么", "c"), ("先把方小姐这段看完", "s")]),
        ("打开书稿页，方芷莲和程玥笙都已经有内容。你先翻哪份？", "trace play",
         [("方芷莲的，想知道她后来怎么想", "o"), ("程玥笙的，想对照酒楼那几幕", "p")]),
        ("超时空通讯里已经有历史轨迹了。你想先做什么？", "paths trace",
         [("翻看刚经历的那一段", "p"), ("接着玩，等这一章完了再一起翻", "g")]),
    ]),
    ("第一次来到民国", "回忆不要求走完人际路线的早期人物和视听。", [
        ("最先让你相信主角穿越了的是什么？", "store first play",
         [("酒楼里的人和日常", "a"), ("方芷莲追问通讯器时的反应", "p")]),
        ("第一章记得最牢的一个会面是哪次？", "first early",
         [("遇上长得像故人的老板娘", "p"), ("和方芷莲第一次谈来历", "o")]),
        ("回想小葵卖花，你第一时间想到什么？", "early trace",
         [("那时还拿着花站在街上", "a"), ("自己当时犹豫该买一支还是都买", "r")]),
    ]),
    ("到报馆后记住了什么", "通过可替换的角色和文戏回忆区分所爱体验。", [
        ("想起顾欣凡，你先记起哪段？", "early middle",
         [("第二章跟她一起卖书", "o"), ("后面她问要唱哪首歌", "a")]),
        ("谈到洋子时，你印象更深的是哪件小事？", "early middle",
         [("把钱包送回去那一段", "r"), ("在报馆午饭前和她一起做饭", "h")]),
        ("十年之后的方芷莲，你更在意她在哪一幕？", "early store",
         [("重逢时问你为何回来", "o"), ("她谈起为什么要继续原来的约定", "s")]),
    ]),
    ("自己怎么玩剧情线", "把第一次直觉、回看和收藏都问到实际行为。", [
        ("重看第一章流程图时，你记得自己先做的是什么？", "paths early",
         [("找出当时空着的支线", "c"), ("回去看对我影响最大的一次对话", "o")]),
        ("你碰到第一个明显不同的分支后，更记得哪种感觉？", "store early",
         [("原来一句回答会让人换个态度", "p"), ("想先沿自己那次选择一直看下去", "r")]),
        ("回看这作的塔罗，你最喜欢哪部分？", "store cards",
         [("专门找那些还没解开的卡", "c"), ("卡翻开后还能多了解一个人", "o")]),
    ]),
    ("还想重看哪一幕", "用不同节次与故事线收集让重玩愿望对应真实内容。", [
        ("熟悉前两章后，只挑一幕回来会选哪段？", "first early",
         [("酒楼重新遇到老板娘", "a"), ("第二章在街上再见卖花的小葵", "o")]),
        ("你会把哪个菜单介绍给刚认识这作的人？", "paths trace store",
         [("能看时间变化的历史轨迹", "p"), ("补齐人物塔罗的收集页", "c")]),
        ("看过至少一个结局后，你最想回去找什么？", "trace play paths",
         [("没有点过的一个分支", "w"), ("这一回最喜欢的人物书稿", "s")]),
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
            'interpretation_boundary': "问题只问影像中的对话、银元、时空分支、书稿、卡牌和回看体验。剧情均为游戏内的架空故事。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.game-of-fate-2-century-promise", "命运游戏2：百年之约", ["steam-3218600"],
    "Steam Windows 本体《命运游戏2：百年之约》（App 3218600，2025-01-14 发布，公开 Build 21065575）。按简中章节名、分支文字和菜单对照。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("正篇 1 至 8 章，区分 3241580 试玩与另外发行的一、三代。",
           "多结局与后期内容均有第一至第四章相关的替换。具体分支采用 Steam 实机对照，保留当次片段真实选项。",),
)]
