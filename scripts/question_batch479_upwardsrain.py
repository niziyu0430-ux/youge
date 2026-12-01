from question_authoring import SIGNALS, pack


PREFIX = "RAIN479"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "简中 Steam 正式商店", "https://store.steampowered.com/app/3449030/Upwards_Rain_The_Post_Office_of_Farewells/?l=schinese", "official_store", "见习小雨、米拉、米佐尔、尼芙、凯尔、彼方邮局、邮票、配音与游戏内百科。", "本体与外部原声、合辑分开。"),
    reference("dev", "Studio Élan 官网玩法", "https://vnstudioelan.com/our-titles/upwards-rain/", "official_documentation", "邮票拼接词组、手绘插画、英文配音、世界百科。", "区分邮票玩法和固定故事结局。"),
    reference("version", "公开 Windows 分支", "https://steamdb.info/app/3449030/depots/", "community_reference", "Windows 原生和公开 Build 25742285。", "不混其他商店分发。"),
    reference("cn", "制作组简中实装公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165552529", "official_documentation", "本体正式更新简体与繁体中文。", "不用旧英文菜单作为题面。"),
    reference("patch", "制作组菜单与成就补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1803527891915072", "official_documentation", "其他菜单直接显示成就进度、若干音量选项。", "仅适用于当前版本仍可见的基础界面。"),
    reference("guide", "阿嘎：正式版中文实机成就与解谜", "https://steamcommunity.com/sharedfiles/filedetails/?id=3770025641", "firsthand_gameplay", "书桌、洗衣篮、书架、毛绒玩偶、鸽子、栖木、风铃、存档和维塔村轶事。", "不引用现实规避步骤；只保留虚构物件和游戏按钮。"),
    reference("ach", "Myosotis Mai：通关后五篇短文和章节实机", "https://steamcommunity.com/sharedfiles/filedetails/?id=3545158469", "firsthand_gameplay", "第一章房间，第三章满是鸽子的储藏室，五角色短篇，解法试错与存读。", "题面尽量用简中对应情境。"),
    reference("hat", "Grass：帽子谜题实机记录", "https://steamcommunity.com/sharedfiles/filedetails/?id=3514740923", "firsthand_gameplay", "洗衣篮、房间柜子、画桌，存档重试与自动恢复。", "只支持虚构可见动作或读档。"),
    reference("tree", "官方截图：彼方邮局外", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/306608cc12add22be54908c17178f1e2ac708a42/ss_306608cc12add22be54908c17178f1e2ac708a42.1920x1080.jpg", "official_documentation", "树根下邮局招牌、外观和开场旁白。", "当作阅读画面。"),
    reference("words", "官方截图：小雨展示邮票", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/a18a3d75dc5d1942925b15af8cba4d65bbe39bc9/ss_a18a3d75dc5d1942925b15af8cba4d65bbe39bc9.1920x1080.jpg", "official_documentation", "小雨与米拉对话，第一次介绍三张图样。", "不根据图案自行创造词汇。"),
    reference("room", "官方截图：小雨的房间", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/e1bb5d51f6b20973d7ec0def967cd2f4bcc70724/ss_e1bb5d51f6b20973d7ec0def967cd2f4bcc70724.1920x1080.jpg", "official_documentation", "书桌、柜子、洗衣篮和蓝色帽子的对白。", "配合实机指南验证点击物件。"),
    reference("hall", "官方截图：飞舞信纸与米拉", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/82fd1a79f1eb1755109003c8acb2360da45162b0/ss_82fd1a79f1eb1755109003c8acb2360da45162b0.1920x1080.jpg", "official_documentation", "巨树邮局内部悬挂彩色物品，米拉抬头。", "不混其他章节的穿行办法。"),
    reference("board", "官方截图：检查告示牌", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/5dd92c056885f5de150ece9838d2b16b12ebe9f7/ss_5dd92c056885f5de150ece9838d2b16b12ebe9f7.1920x1080.jpg", "official_documentation", "发送、检查告示牌、向上吧，场景上的虚线交互框。", "不猜默认交互顺序。"),
    reference("neve", "官方截图：尼芙", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/067a5ecda37f55d558007d2f1cae632ceb3a502b/ss_067a5ecda37f55d558007d2f1cae632ceb3a502b.1920x1080.jpg", "official_documentation", "尼芙质疑来信，游戏彩色面板与小雨反应。", "只问情节或视听。"),
    reference("wind", "官方截图：高处刮风", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3449030/203ef787daf7293b1f8b3e089d6fe2bb66b29e7e/ss_203ef787daf7293b1f8b3e089d6fe2bb66b29e7e.1920x1080.jpg", "official_documentation", "米拉和小雨在高处谈风，分镜并排。", "不把对话态度写成未证实的选择。"),
]


SLOTS = [
    ("第一次打开邮票", "从简中的首个场景选择先看线索还是用邮票。", [
        ("小雨刚把邮票摊给米拉看。你先想试什么？", "words dev",
         [("先看看每张邮票能和哪些词连用", "p"), ("先挑一张，看看发出去是什么样", "i")]),
        ("画面里能检查告示牌，也有别的虚线框。你先点哪边？", "board",
         [("先把告示牌的文字读完", "p"), ("先点一下周围的框，认认那些地方", "w")]),
        ("小雨的小屋里，米拉刚戴上蓝帽。你想先检查什么？", "room guide",
         [("书桌，看看有没有新东西", "w"), ("角落里的洗衣篮", "i")]),
    ]),
    ("房间里的两种试法", "区分照有提示处调查或试有趣的组合。", [
        ("帽子谜题刚开始，书桌和洗衣篮都能点。你先试什么？", "guide hat",
         [("看看书桌是否能检查", "p"), ("拿“向上吧”试试洗衣篮", "i")]),
        ("第一次试书桌后，米拉能动手画画了。你想怎么接着试？", "guide hat",
         [("先让米拉画完，看看会出现什么", "a"), ("下轮改试别的屋内物件", "i")]),
        ("书架有互动，旁边还有毛绒玩偶。你打算先做什么？", "guide room",
         [("检查书架，再想邮票怎么用", "p"), ("试试能对毛绒玩偶用哪张邮票", "c")]),
    ]),
    ("结果出来以后怎么做", "用已证实的存读、重复查看与选其他词语做决定。", [
        ("第一次想试找帽子，你怕过关后回不来。会怎么办？", "guide ach hat",
         [("先存下，再把想试的玩法轮一遍", "y"), ("顺着第一种思路玩，等下回再试", "f")]),
        ("洗衣篮翻过一遍，还是没发现新东西。你会怎么办？", "guide ach",
         [("再换张邮票看看它会不会变", "i"), ("先去查房间里的其他物件", "w")]),
        ("帽子谜题已经解了，成就还没亮。你会怎么安排？", "ach hat patch",
         [("读回这段，看看能不能试全", "k"), ("先让小雨和米拉接着出门", "s")]),
    ]),
    ("眼前有事，也有小发现", "比较早期场景、鸽子和简单道具。", [
        ("米拉在满是种子和鸽子的房间停下。你准备先点哪里？", "ach guide",
         [("先检查米拉，看看她怎么样", "o"), ("先看看房间里还有哪些物件", "w")]),
        ("鸽子已经能互动，剧情也能继续。你会先做什么？", "guide ach",
         [("先摸一下鸽子", "h"), ("接着米拉那边的故事", "s")]),
        ("彼方邮局外有文字介绍，树边还画着告示牌。你想先看什么？", "tree board",
         [("先读介绍，弄清这家邮局是干嘛的", "p"), ("先看树根下的邮局画成什么样", "a")]),
    ]),
    ("往高处走时先顾什么", "用实际词语、栖木和风铃场景考察关注。", [
        ("进裂缝后，风铃、栖木和地砖都能检查。你先研究哪件？", "guide",
         [("先看看风铃能不能动", "a"), ("先检查地砖，看看位置有没有关系", "p")]),
        ("米拉接手查看机关时，眼前有栖木和地砖。你先去哪里？", "guide",
         [("先看看地上的栖木", "w"), ("先注意地砖上能不能连线", "p")]),
        ("小雨说她没办法直接带米拉飞过去。你这会儿先留神什么？", "wind words dev",
         [("看看她刚才讲的难处", "o"), ("等邮票菜单开，看看能用哪些词", "b")]),
    ]),
    ("交替阅读画面和对白", "在具体家门口、树内和人物画面弥补解谜进度差异。", [
        ("游戏先画出开在树根的邮局，旁边有故事说明。你会怎么读？", "tree",
         [("把开场旁白看完再点下一句", "s"), ("先看看邮局外面画了哪些东西", "a")]),
        ("米拉抬头，头顶像飘着一大群彩色信纸。你第一眼想看哪儿？", "hall",
         [("先看看这些信纸是不是都在动", "a"), ("先看米拉的表情和这幕的对白", "o")]),
        ("尼芙说没查到对应的来信。你会怎么往下看？", "neve",
         [("接着看她打算怎么帮忙", "o"), ("多停一下，想想米拉要找的信怎么回事", "p")]),
    ]),
    ("在读故事前后的选择", "用事实确认过的界面，选择收看或补游戏内资料。", [
        ("听完米拉说那封信没到，你还不知道海裔族是什么。会怎么办？", "store dev",
         [("先翻游戏内百科弄懂", "p"), ("先看米拉和小雨接着去哪儿", "s")]),
        ("画面切到小雨房里，你更想先体验哪一部分？", "room words guide",
         [("先听完她介绍自己的邮票", "h"), ("先点刚亮起来的交互物件", "i")]),
        ("通关后，“其他”里多了维塔村轶事集。你先翻谁的短篇？", "ach guide",
         [("先读米拉那篇", "o"), ("先读米佐尔那篇", "w")]),
    ]),
    ("继续玩还是整理过的地方", "利用见过的成就、百科、潜在奖励与能力提示。", [
        ("游戏里能直接读彼方邮局的世界设定。你什么时候翻它？", "store dev",
         [("遇到陌生称呼就打开看看", "p"), ("先往下读，停下来时再补", "g")]),
        ("要下线时刚到小雨的帽子谜题。你怎么收尾？", "hat ach",
         [("把屋内画面存下，下次回来再试", "y"), ("先试一下其中的物件，再停", "i")]),
        ("通关后回到“其他”，你会先看什么？", "ach guide patch",
         [("先看看还没拿哪些成就", "k"), ("先点开维塔村的短篇", "s")]),
    ]),
    ("难忘的邮局画面", "以实物和取景差异作回顾。", [
        ("不翻截图，你先想起巨树邮局的哪里？", "tree hall",
         [("树根下那座小邮局", "h"), ("里面满天的彩色信件", "a")]),
        ("小雨的房间，你还记得哪个角落？", "room guide",
         [("画画用的书桌和格子柜", "a"), ("总想再检查一次的洗衣篮", "i")]),
        ("回想头一次翻出邮票，你最容易记住什么？", "words board",
         [("小雨展开邮票时的样子", "o"), ("在场景里选词送出去的样子", "b")]),
    ]),
    ("哪段最像朋友", "回想确认过的角色感情和可选互动。", [
        ("回想小雨头一次帮米拉，什么让你记得更久？", "store words",
         [("她愿意弄清那封没到的信", "o"), ("她还想让别人看到自己能当信使", "r")]),
        ("第一次找到米拉身边那群鸽子，你还记得什么？", "guide ach",
         [("互动里居然能摸摸鸽子", "h"), ("小雨关心缩在一边的米拉", "o")]),
        ("想起尼芙对来信的判断，你更多在想哪件事？", "neve store",
         [("她其实很用心想弄明白发生了什么", "o"), ("明明找不到来信，还会不会有别的解释", "p")]),
    ]),
    ("想再玩哪个小机关", "分别问不同早期与深处实际可玩的操作回顾。", [
        ("回想帽子谜题，哪种时候更有趣？", "guide hat",
         [("多试几个词，看看哪里会出错", "i"), ("想出能接下去的组合", "p")]),
        ("到了裂缝那段，你记得最清楚的是什么？", "guide",
         [("那几块得仔细看的地砖", "p"), ("找到栖木和风铃之后能继续了", "g")]),
        ("回看告示牌的邮票界面，有哪部分更合你胃口？", "board dev",
         [("先查具体的东西再组合词", "p"), ("自己点不同的地方试反应", "i")]),
    ]),
    ("想留下的内容", "对自然完成和可选内容保留早期入口。", [
        ("见到米拉和小雨谈起风的画面，哪一部分留下的印象更深？", "wind",
         [("两个人并排的小分镜", "a"), ("想飞过去却暂时做不到的那段对白", "s")]),
        ("通关之后再来一次，你最想补哪块？", "guide ach patch",
         [("回到小雨屋里，补没试过的办法", "i"), ("从菜单翻开一篇维塔村轶事", "s")]),
        ("如果给同样玩过的人挑一幕重看，你会选什么？", "tree words",
         [("巨树下第一次出现邮局", "a"), ("小雨摊出邮票给米拉看", "o")]),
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
            'interpretation_boundary': "题目只问邮票解谜、物件、画面、角色、百科、存档和通关短篇。分支选项是解谜尝试和阅读选择。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.upwards-rain-post-farewells", "小小信使:青空上的告别", ["steam-3449030"],
    "Studio Élan 的 Steam Windows《小小信使:青空上的告别》（App 3449030，2025-07-01 正式发售，默认 Build 25742285），含官方简中本地化。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("优先照简中现行版称呼。第一章与基础功能都可作为深处场景、结尾或可选故事的替换。",
           "本体主章有固定叙事，邮票玩法的尝试和视听取舍不作多结局。",),
)]
