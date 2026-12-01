"""阿瑟尔的烙印 Steam Windows 本体问卷。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("NAZ_store", "Kagura Games 尼夫海姆的猎人 简中 Steam",
           "https://store.steampowered.com/app/965670/?l=schinese",
           "official_store", "阿瑟尔和匠人同伴、公会声望、素材加工、支线、城镇像素美术。"),
    source("NAZ_inn", "官方贵族鸢鸟亭实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/965670/ss_25a7979c514eecce23ef504550525a1659a20555.1920x1080.jpg?t=1749284513",
           "official_store", "旅店黑钢琴、木地板、窗台、天数、天气、信息栏和地点指示。"),
    source("NAZ_sari", "官方任务柜台纱莉实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/965670/ss_d73efdd0c371d189eaaaa67bdfdb194cd9f8d1a5.1920x1080.jpg?t=1749284513",
           "official_store", "任务柜台、纱莉与阿瑟尔的对话立绘、木架。"),
    source("NAZ_shop", "官方加工屋莉塔对话实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/965670/ss_d42e8ae9649d1b3209788366beaf9a324cd6574f.1920x1080.jpg?t=1749284513",
           "official_store", "加工屋地点牌、莉塔与匠人话题、石墙和暖光。"),
    source("NAZ_first", "官方第一天柜台对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/965670/ss_63fe278f7ae7c51b16f5d97fd86ca15cd61e5843.1920x1080.jpg?t=1749284513",
           "official_store", "任务柜台、纱莉来到尼夫海姆后的早晨问候。"),
    source("NAZ_goro", "官方贵族鸢鸟亭高罗·穆恩对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/965670/ss_ee32da84846e677437acc588680d9cc8dce7aa99.1920x1080.jpg?t=1749284513",
           "official_store", "高罗·穆恩在旅店与阿瑟尔见面，背景木架。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("guild", "任务柜台先后", (
        ("到任务柜台遇到纱莉，你打算先接委托还是先听她说完？",
         "先挑一件柜台委托|听完纱莉刚起的话题", "q s", "NAZ_sari NAZ_store"),
        ("纱莉在来尼夫海姆的第一个早晨打招呼，你会留意什么？",
         "读问候认一下公会里的人|找柜台能接的第一封委托", "r q", "NAZ_first NAZ_store"),
        ("空下来又回到柜台，你这次想干嘛？",
         "问公会有没有新任务|停下来看看纱莉还有什么话", "q o", "NAZ_sari NAZ_store"),
    )),
    ("workshop", "加工屋和莉塔", (
        ("攒下材料进了加工屋，你优先做衣装还是先找莉塔？",
         "核对够做哪套衣装|把莉塔刚提起的话题听完", "b s", "NAZ_shop NAZ_store"),
        ("加工屋临走前还有一点时间，你会多看看什么？",
         "加工新套装要用哪些材料|莉塔站的那间屋子和摆设", "p a", "NAZ_shop NAZ_store"),
        ("你已有一套常用衣装，下一次加工会怎么选？",
         "做一套能带来新能力的|留材料，继续习惯现在这套", "i h", "NAZ_store NAZ_shop"),
    )),
    ("inn", "贵族鸢鸟亭中休整", (
        ("到了贵族鸢鸟亭，先在钢琴旁转一圈还是找人说话？",
         "先看看钢琴和木楼梯|先把旅店见到的人认一遍", "a o", "NAZ_inn"),
        ("贵族鸢鸟亭进门有好几处角落，你先跑哪？",
         "往黑钢琴和柜台那边转|沿木地板去看看楼梯口", "a w", "NAZ_inn"),
        ("只剩几分钟待在亭里，你会用它做什么？",
         "听完遇见的冒险者说什么|把旅店的像素布置大致看完", "s a", "NAZ_goro NAZ_inn"),
    )),
    ("reputation", "公会声望与城镇", (
        ("想问当地人关于尼夫海姆的消息，你从哪开始？",
         "先去提公会声望再问|先听商人或冒险者的闲聊", "g o", "NAZ_store"),
        ("公会进度涨了一点，下一件事你怎么选？",
         "按柜台委托继续做下去|回城里问刚认识的人", "q o", "NAZ_store NAZ_sari"),
        ("今天时间只能接一件事，你优先哪个？",
         "做能推进公会声望的委托|帮一个在闲聊里遇到的居民", "g r", "NAZ_store"),
    )),
    ("dailypanel", "天气地点与信息栏", (
        ("右上晴朗徽章和天数都在，你出门前先看什么？",
         "先认今天的天气图案|先看自己已经到了第几天", "w y", "NAZ_inn"),
        ("贵族鸢鸟亭里想看清像素背景，要收起信息栏吗？",
         "先收起来看屋里摆设|留着，随时看刚发生的消息", "a p", "NAZ_inn"),
        ("画面提示可以直接前往地点，你会用它做什么？",
         "选加工屋去处理素材|先在当前的旅店认认地方", "q w", "NAZ_inn NAZ_shop"),
    )),
    ("resources", "收下与加工的取舍", (
        ("做完委托带回素材，你先拿来做新衣装还是留着？",
         "先做缺的一件冒险用衣装|攒着等确定要做哪套", "b y", "NAZ_store NAZ_shop"),
        ("东西既能换冒险资金又能用于加工，你这次先怎么处理？",
         "留里头最想用来加工的|先把有余的换成资金", "c y", "NAZ_store"),
        ("之前没做过的衣装会给新能力，你想在哪花时间？",
         "进加工屋试一种新做法|先留材料继续眼下的委托", "i q", "NAZ_store NAZ_shop"),
    )),
    ("conversation", "对话与个人支线", (
        ("高罗·穆恩主动招呼阿瑟尔，你会先看表情还是读到结尾？",
         "把当时见面的对白读完|先认这位冒险者的表情", "s a", "NAZ_goro"),
        ("在旅店刚听完高罗的几句话，你更想接去哪？",
         "继续听其他冒险者有何烦恼|回任务柜台接下一件委托", "o q", "NAZ_goro NAZ_store NAZ_sari"),
        ("加工屋遇到了莉塔，你打算怎么接这段？",
         "从头听清她来找匠人的原因|先确认进屋原本要做的加工", "s q", "NAZ_shop NAZ_store"),
    )),
    ("journey", "公会主线与自己的步调", (
        ("阿瑟尔正找烙印的答案，你会给今天留哪段时间？",
         "先跟着柜台委托走主线|在边境镇里多留一会认路", "q w", "NAZ_store NAZ_inn"),
        ("刚有一段闲话跟冒险无关，你会怎么走接下来的几个街角？",
         "沿闲话去找提到的人|按自己原定的委托往下做", "w q", "NAZ_store"),
        ("下一次回尼夫海姆，你优先准备什么？",
         "把组合好的材料拿进加工屋|找公会同伴问问有没有新线索", "b o", "NAZ_store NAZ_shop"),
    )),
    ("town", "镇里场景回顾", (
        ("你更容易记住尼夫海姆哪个室内画面？",
         "钢琴与木楼梯的贵族鸢鸟亭|石墙和炉火的加工屋", "h a", "NAZ_inn NAZ_shop"),
        ("回想刚到公会，你更记得哪个细节？",
         "柜台的纱莉跟阿瑟尔打招呼|旅店右上写着第一天", "s w", "NAZ_first NAZ_inn"),
        ("要用一张截图记住城镇，你选哪张？",
         "木架后面摆着瓶子的任务柜台|旅店中间的黑钢琴", "o a", "NAZ_sari NAZ_inn"),
    )),
    ("people", "角色对话回顾", (
        ("阿瑟尔刚到尼夫海姆时，你印象最深的是谁？",
         "任务柜台的纱莉|旅店的高罗·穆恩", "s o", "NAZ_first NAZ_goro"),
        ("回想加工屋那段对话，让你更想回看哪块？",
         "莉塔和匠人的话题|屋里像素光影的样子", "s a", "NAZ_shop"),
        ("一开始居民不太愿意透话，你最喜欢的是哪种进展？",
         "有人肯聊他手头的小烦恼|公会委托慢慢积起声望", "o g", "NAZ_store"),
    )),
    ("longterm", "长期养成回顾", (
        ("使你收材料收得最勤的原因是什么？",
         "终于能做出一套没见过的衣装|想把常用装备日常补齐", "c g", "NAZ_store NAZ_shop"),
        ("玩过好几段委托后，哪项成长最让你记住？",
         "公会里能问到的消息更多|加工以后看见角色的新能力", "s b", "NAZ_store"),
        ("你拿新素材回到镇上的习惯是什么？",
         "先核实加工屋会用掉什么|看公会还有没有新的事", "y q", "NAZ_store NAZ_shop NAZ_sari"),
    )),
    ("visual", "信息与风格回顾", (
        ("在贵族鸢鸟亭里，你更常看哪个细节？",
         "画面顶上的天数和天气|木房间里的绿地毯与钢琴", "y a", "NAZ_inn"),
        ("任务柜台和加工屋都放了名字牌，你平时靠什么认地点？",
         "先看画面左上的地名|看后面是木架还是石墙", "p w", "NAZ_sari NAZ_shop"),
        ("下次重新打开阿瑟尔的冒险，你更想接上哪一部分？",
         "找公会的人把故事继续下去|回去看完成加工后变化在哪里", "s f", "NAZ_store NAZ_sari NAZ_shop"),
    )),
]


PACKS = [pack(
    "niplheimazel", "尼夫海姆的猎人：阿瑟尔的烙印", ["steam-965670"],
    "Black Train《尼夫海姆的猎人：阿瑟尔的烙印》，Steam 965670，简体 Windows 本体",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("取任务柜台、阿瑟尔与公会伙伴、加工屋、旅店及天气地点信息。材料与声望使用本体说明；只写普通冒险、人物与城镇，不依赖额外内容。",),
)]
PACKS[0]['sources'] = SOURCES
