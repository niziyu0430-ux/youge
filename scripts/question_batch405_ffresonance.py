"""The released FINAL FANTASY RESONANCE Windows PC edition."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FFRES_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Square Enix Steam 简中标准本体",
           "https://store.steampowered.com/app/3259780/?l=schinese",
           "Windows 正式发行、简中评测和正式中英名称；覆盖幻兵水晶、破防、共鸣、像素3D、吉尔伽美什、竞技场等本体内容。",
           "单机本体，排除魔导与秘传DX包、预购或试玩独立入口。"),
    source("LAUNCH", "Square Enix 正式上市公告",
           "https://press.es.square-enix.com/en-GB/SQUARE-ENIX-FINAL-FANTASY-RESONANCE-IST-JETZT-FUR-ALLE-AKTUELLEN-PLATT",
           "Steam Windows 已正式发行；完整版包括飞空艇、单人故事、隐藏内容和幻兽。",
           "试玩存档可过渡；题目以完整正式版为准。"),
    source("STORY", "Square Enix 角色、开场、大地水晶与破防",
           "https://www.square-enix.com/asia/newsportal/en/topics/FFRS/post02.html",
           "格兰谢尔特、雷因和拉斯韦尔关系、土之神殿水晶、菲娜随队、实时行动顺序栏、单独和全体破防奖励回合。",
           "只写虚构的角色对话和回合画面。"),
    source("VISION", "Square Enix 幻兵、场景与队伍说明",
           "https://www.square-enix.com/asia/newsportal/en/topics/FFRS/post03.html",
           "可单角色装备一个幻兵；习得能力可以在上限内跨幻兵保留；全体破防每次仅一个共鸣，光之祠堂与跨作英雄、飞空艇地图、角色支线。",
           "蒂娜、光之战士等是幻兵，非替换主角指称。"),
    source("PLAY", "Square Enix 地图、收集与小游戏",
           "https://www.square-enix.com/asia/newsportal/en/topics/FFRS/post04.html",
           "水都、工都、机械鸟、艾琳精金、跳绳、捉莫古力、碎片、竞技场及武具。",
           "使用上市公告确认的本体内容。"),
    source("END", "Square Enix 后期地图、幻兽与隐藏地城",
           "https://www.square-enix.com/asia/newsportal/en/topics/FFRS/post06.html",
           "魔道都市密西迪亚、魔法国背景、拥有不同演出的幻兽、洞中强敌和高难地城、终极挑战。",
           "只写个人喜好，避开数值最优打法。"),
    source("DIALOGUE", "Ludens 正式版逐章对话选择实录",
           "https://www.ludens.com.tw/final-fantasy-resonance-choices/",
           "记录土之神殿、赛莲之后、莉德、尼科尔与拉斯韦尔等真实三选一；雷鸣山收费两条路；光之祠堂问答不改结局。",
           "改写可按意愿选的答法，不引用原台词或包装为剧情大分支。", "firsthand"),
    source("WALK", "Steam PC 正式版亲玩与界面记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3824656568",
           "米特拉港边、水洞船厅、光之莫古力、克劳德祠堂、十二武具台座、城镇跳绳和同行对话。",
           "采纳可现场复核的场景，不复制路线、解谜或敌人打法。", "firsthand"),
    source("PARTY", "Ludens 正式版成员及专属委托实录",
           "https://www.ludens.com.tw/final-fantasy-resonance-party-members/",
           "莉德的机械鸟、尼科尔协助、密西迪亚之花、菲娜召唤利维坦、魔人菲娜另行入队的时期。",
           "不脱离正式故事的解锁前提。", "firsthand"),
    source("FORGE", "Ludens 正式版精金锻造实录",
           "https://www.ludens.com.tw/final-fantasy-resonance-adamantite/",
           "精金是有限素材，艾琳可为雷因、菲娜等指定同伴做专属物品；第4章竞技场掉落、第5章才能委托。",
           "题面设为解锁后；只问虚构角色分配。", "firsthand"),
    source("SHARDS", "繁体中文正式本体石板碎片实机",
           "https://www.youtube.com/watch?v=Q5b9GbRxlIA",
           "前八章一手录屏，米特拉等地、雷鸣山、水都、密西迪亚的可收集碎片。",
           "用场景与收集目标，不复述逐步地图路径。", "firsthand"),
    source("MAPCN", "游戏简体中文任务图鉴",
           "https://ffrs.fireemblem.top/%E4%BB%BB%E5%8A%A1%E5%9B%BE%E9%89%B4.html",
           "米特拉镇、雷根等简中游戏名称与主线目标记录。",
           "词名与证据交叉核对、只用公开游戏文字入口。", "firsthand"),
    source("CINEMA", "Square Enix 正式玩法预告",
           "https://www.youtube.com/watch?v=BJl6QvjFpsA",
           "展示像素过场、回合制与动态镜头、历代幻兵登场和飞空艇。",
           "本体正式情境需有最终发行或实机交叉来源。"),
]


GROUPS = [
    ("眼前的岔路", "在正式地图的真实上下文选择先走的地方", [
        ("米特拉港边", "刚到米特拉镇，码头能逛，镇里也有人认识雷根。你先去哪？",
         [("去码头转一圈，看看港口是什么样", "w"), ("进镇听听雷根的事", "s")], "WALK"),
        ("雷鸣山两条路", "雷鸣山能花1000 GIL走岔路，也能走原路。你今天选哪条？",
         [("花游戏币，走遇敌少的路线", "pace_flexible"), ("走原路，顺便找沿途的石板碎片", "c")], "DIALOGUE"),
        ("飞空艇首航", "飞空艇刚到手，主线有下一站，地图上也有以前去不了的洞穴。你先飞哪？",
         [("飞过去看看洞穴入口", "w"), ("飞到下一站，跟着主线走", "q")], "VISION"),
    ]),
    ("同行的人怎么说", "按正式剧情的两个以上真实对话取向选择", [
        ("土之神殿回答", "土之神殿里，雷因要向队友交代这趟怎么走。你会怎么说？",
         [("我带头，跟着走", "y"), ("先调查，遇到不对就回来", "pace_flexible"),
          ("大家互相照应，发现什么就说一声", "o")], "DIALOGUE"),
        ("赛莲后的菲娜", "赛莲那段结束，菲娜还在想该怎么帮忙。你更想跟她说什么？",
         [("我们需要你一起出力", "g"), ("你一直在帮我们，因为我们是伙伴", "o"),
          ("照顾队伍的那一头就交给你", "y")], "DIALOGUE"),
        ("莉德谈哥哥", "莉德为哥哥的变化难过。轮到你回应，会说什么？",
         [("他变了，可能有没说出口的原因", "p"), ("隔得再远，你们还是家人", "s"),
          ("先打起精神，我们都陪着你", "o")], "DIALOGUE"),
    ]),
    ("给谁配幻兵", "在游戏能力槽和阵型内做选择", [
        ("幻兵上限", "一个角色只能带一个幻兵。新拿到蒂娜，你更想怎么配？",
         [("交给擅长魔法的队友，强化原来的长项", "g"), ("交给我常带的物理队友，增添几种魔法", "b")], "VISION"),
        ("尼科尔入队", "水洞里尼科尔刚入队，场上只有四个位置。你这趟会动阵容吗？",
         [("换上尼科尔，现在就试他的支援", "i"), ("保留熟悉的四人，过完水洞再换", "y")], "WALK"),
        ("跨幻兵能力", "换幻兵后还能装以前学过的能力，但容量有限。你保留哪类？",
         [("熟悉的恢复能力，遇到情况也有准备", "y"), ("换上一种以前配不出来的组合", "b")], "VISION"),
    ]),
    ("回合里的一步", "在虚构破防、时间轴和共鸣界面决定优先项", [
        ("单一与全破防", "一只魔物快破防，旁边另一只还有不少量表。你这一轮想做什么？",
         [("先拿下快破防的，拿到一次额外行动", "f"), ("为一起破防多试一轮，争取全队都有额外行动", "p")], "STORY"),
        ("时间轴一眼", "准备选指令，时间轴显示队友等会儿就行动。你先看什么？",
         [("对一下接下来谁先动，再选自己的指令", "navigation_information_review"), ("按平时熟悉的连招选，看看这一轮结果如何", "t")], "STORY"),
        ("共鸣只有一个", "全体破防触发了，共鸣只能选一个。你更常挑哪类？",
         [("能给队友加效果的，为后面留点余地", "y"), ("挑大家还没看过的演出，顺便试试它", "a")], "VISION"),
    ]),
    ("城镇里的消遣", "在本体小游戏和收集之间决定停留", [
        ("水都跳绳", "水都旅店附近有人玩跳绳。你只剩几分钟，会停下来吗？",
         [("跳一轮，看能不能比上次多跳几下", "t"), ("去水车附近转转，看水都另一边", "w")], "WALK"),
        ("密西迪亚莫古力", "密西迪亚有捉莫古力的小游戏，你还没见到樱。先做哪件？",
         [("在街上和莫古力玩一轮", "o"), ("先去樱家，看看她要说什么", "s")], "WALK"),
        ("石板公主", "见到忘却之宫的谜之公主，手里的石板碎片能交了。下一步你想做什么？",
         [("先交一批，看看现在有什么回报", "c"), ("继续跑这章，下次回来再一起交", "q")], "FORGE"),
    ]),
    ("成长绕个弯", "用已有资源整理期望的成长方向", [
        ("送艾琳精金", "艾琳能用手里这份精金做专属装备。你现在先给谁做？",
         [("先给雷因，让他守护队伍时更稳", "y"), ("先给菲娜，补强队伍常用的恢复", "g")], "FORGE"),
        ("升级机械鸟", "工坊里能给莉德的机械鸟接下一项升级委托。你会接吗？",
         [("接，想看机械鸟能多学什么", "g"), ("先留现有版本，继续莉德的主线", "s")], "PARTY"),
        ("魔石觉醒", "光之莫古力能用现有魔石碎片觉醒幻兵。你打算用给谁？",
         [("用在常带的幻兵上，补齐熟悉的那套", "g"), ("给刚拿到的幻兵，看看多了什么能力", "b")], "WALK"),
    ]),
    ("多玩一段", "选择一个真实的本体挑战或先离开", [
        ("竞技场阶级", "竞技场开放了下一阶的比赛。你今天打它，还是回之前的阶级？",
         [("进新阶级，看看对手变了什么", "t"), ("去以前的赛段，把还缺的首通报酬补上", "c")], "PLAY"),
        ("武具之间", "手里正好有一件古武具。到十二武具之间，你这就挑战对应台座吗？",
         [("现在进去，试试这支队伍能做到哪", "t"), ("先记下位置，再去多收几个幻兵", "c")], "WALK"),
        ("洞穴门口", "在大地图绕进一处洞穴，里面的强敌还没打过。你会现在去看吗？",
         [("进去看看，想知道最里面等着什么", "w"), ("留到队伍能力齐些，再回来完成", "g")], "END"),
    ]),
    ("继续哪一段", "取舍已有入口、支线或个人故事", [
        ("港口出发前的祠堂", "大港外有克劳德的祠堂。开船前，你打算先去看看吗？",
         [("进祠堂，想看看这次怎么遇见克劳德", "c"), ("先出海，想早点看看下一段故事", "s")], "WALK"),
        ("水都对话提示", "回到水都，弹出了聊尼科尔的提示。你是停下来听，还是继续赶路？",
         [("听完，想多知道他为什么在意家乡", "r"), ("继续往下一个剧情地点走", "q")], "WALK"),
        ("樱的花", "再到密西迪亚，樱的「密西迪亚之花」支线也开了。你今天做哪件？",
         [("先去和樱聊，把她的这段故事走完", "s"), ("继续现在的主线，回城后再做", "q")], "PARTY"),
    ]),
    ("最有感触的人", "回忆正式版人物关系和一次具体剧情", [
        ("两位骑士", "刚进土之神殿的那段，你对雷因和拉斯韦尔哪一点印象更深？",
         [("雷因总想承担全队的决定", "r"), ("他们从小一起长大，话不多也能懂彼此", "o")], "STORY"),
        ("尼科尔故乡", "回想「尼科尔的工作」，更让你惦记的是什么？",
         [("他怎么一步步接过守护家乡的事", "s"), ("菲娜后来能召唤利维坦带来的变化", "g")], "PARTY"),
        ("飞艇工程师", "回想莉德带机械鸟入队，你印象更深的是哪里？",
         [("她在工坊里一路折腾自己的发明", "r"), ("看机械鸟后来一个个学会新本事", "g")], "PLAY"),
    ]),
    ("光和声音", "回忆本作的像素演出、共鸣与幻兽呈现", [
        ("开场水晶崩裂", "土之神殿的水晶被打碎时，你先记住了什么？",
         [("像素人物突然被大场景包住的镜头", "a"), ("那一刻，雷因和拉斯韦尔的处境变了", "s")], "STORY"),
        ("幻兵共鸣看点", "触发过几次共鸣后，哪一点会让你想再看一次？",
         [("熟人登场时独有的过场动画", "a"), ("那位幻兵和队伍能力配起来的变化", "b")], "VISION"),
        ("幻兽三个回合", "幻兽出场会留上三回合。你喜欢看它的哪一部分？",
         [("看宝石兽怎么把魔法反弹回去", "f"), ("等它最后的专属演出", "a")], "END"),
    ]),
    ("学到东西的瞬间", "回忆能力、队伍和收藏界面反馈", [
        ("容量换装之后", "用新幻兵还带上了旧能力，哪一点最让你觉得值得？",
         [("老搭配还能沿用，这段走得很顺", "y"), ("两个平时分开用的能力终于搭到一起", "b")], "VISION"),
        ("石板差一片", "翻这一路的石板碎片记录，你更在意哪种乐趣？",
         [("交给公主时，收集进度又过了一档", "c"), ("想起为了找一片，在一座城里绕了好几圈", "w")], "SHARDS"),
        ("旧英雄走进新故事", "在光之祠堂见过克劳德或蒂娜。你最记得哪一点？",
         [("隔这么久，又看到以前认识的角色", "s"), ("不同的幻兵放进队伍，效果和印象都在变", "b")], "VISION"),
    ]),
    ("通关后想念什么", "回看本作独有的可选内容与旅行", [
        ("吉尔伽美什印象", "回想吉尔伽美什在这作出现，你最盼再看到什么？",
         [("他突然出场时的说话样子", "r"), ("和这位老角色有关的新剧情", "s")], "STORE"),
        ("摸清高难地城", "回想走完一个可选的高难地城，你最记得哪一步？",
         [("地图上的旁路一个个都查过了", "w"), ("终于用自己熟悉的队伍完成它", "t")], "END"),
        ("飞过主线地标", "开飞空艇之后，有哪个念头更容易把你拉回游戏？",
         [("把以前只能远远看到的地方逛一遍", "w"), ("回到旧城，把队友没讲完的故事听完", "s")], "VISION"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FFRESS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FFRES_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="采用完整原生PC版已实装情境；试玩只覆盖第一章。故事源自 BRAVE EXVIUS 第一季，题目按此单机改编的地图、选项和界面，排除手游、预购与豪华包内容。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="ffresonancesteam", title="FINAL FANTASY RESONANCE（回合制角色扮演）", game_ids=["steam-3259780"],
    scope="2026年10月已发行的 Windows Steam《FINAL FANTASY RESONANCE》标准本体，单人。中文用名采用 Steam 简中与实机译名。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文玩家也用最终幻想共鸣、最终幻想：共鸣和FF共鸣搜索。Steam简中商店核对时显示985篇简中评测。",
        "实机对话保留真实选法，但重新简述文字；雷因等对话的能力值分支不改变主情节。",
    ],
    modes=[dict(id='default', label="FINAL FANTASY RESONANCE（回合制角色扮演） · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
