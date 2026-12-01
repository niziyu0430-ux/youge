from question_authoring import SIGNALS, pack


PREFIX = "CS2CLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜英雄传说：闪之轨迹II：改", "https://store.steampowered.com/app/1450090/II_The_Erebonian_Civil_War/?l=schinese", "official_store", "Windows、开发商、发行商、发行日期、官方语言。", "二代《改》独立 Steam 应用"),
    reference("CLE", "云豹娱乐｜闪之轨迹 I：改、II：改 Windows", "https://www.cloudedleopardent.com/game/sen1sen2/nspc/zh/", "official_documentation", "二代独立应用、移植与高速略过模式。", "只采二代栏目"),
    reference("AIR", "日本 Falcom｜二代的红翼卡雷贾斯", "https://www.falcom.co.jp/sen2/system/system02.html", "official_documentation", "托尔兹学生加入的条件有差异，贝琪交换、学生与坐骑入舰。", "对应二代本体的探索与舰内服务"),
    reference("BOND", "日本 Falcom｜二代羁绊事件", "https://www.falcom.co.jp/sen2/system/system03.html", "official_documentation", "羁绊是与人物相处的事件。", "二代本体；角色与时间经实玩记录复核"),
    reference("NOTE", "日本 Falcom｜二代人物笔记", "https://www.falcom.co.jp/sen2/system/system06.html", "official_documentation", "人物笔记可经推进、委托或专门对话增加。", "本体游戏功能"),
    reference("STORY", "日本 Falcom｜闪之轨迹II第一部故事回顾", "https://www.falcom.co.jp/sen4/introduction/digest/sen2_01.html", "official_documentation", "二代前段黎恩重新寻找伙伴、前往不同地区的人物背景。", "官方回顾中的二代第一部；不采用 IV 机制"),
    reference("SNOW", "日本 Falcom｜二代小游戏与选关问答", "https://www.falcom.co.jp/sen2/special/repo.html", "official_documentation", "滑雪设跑道并随着进度解锁，允许重复挑战。", "沿用二代本体玩法，锁定《改》实玩"),
    reference("PLAY", "轨迹系列 Cafe｜闪之轨迹II及改分章实玩笔记", "https://trails-game.com/walkthrough/coldsteel2-walkthrough/", "firsthand_gameplay", "悠米尔的休息日、滑雪与钓鱼、诺尔德、红翼楼层、学生、人物笔记、贝琪涂装与托利斯塔。", "作者明示兼用于二代原版及二代《改》；场景只采共有内容"),
    reference("BUILD", "SteamDB｜1450090 Windows public", "https://steamdb.info/app/1450090/depots/", "community_reference", "Windows、语言、public 16251088。", "只用于版本校验"),
]


SLOTS = [
    ("温泉乡的第一段空闲", "悠米尔开始可以在村里稍作停留，村及溪谷是不同去处。", [
        ("在悠米尔能自由走动了，你先去哪儿？", "STORY PLAY",
         [("去木灵亭找老板聊聊", "o"), ("去山里看看雪谷", "w")]),
        ("溪谷遇上安娜贝尔，她给了你钓鱼手册。接下来呢？", "PLAY",
         [("在溪谷先钓一条试试", "t"), ("继续走，回村里再钓", "w")]),
        ("悠米尔的同伴各自在镇里。准备休息前，你怎么逛？", "BOND PLAY",
         [("专门去找最挂心的人", "r"), ("把沿途遇到的人都聊一遍", "o")]),
    ]),
    ("雪板与交通", "来自悠米尔雪道和诺尔德高原的独立活动。", [
        ("木灵亭旁的雪道刚开放，你会玩到什么程度？", "SNOW PLAY",
         [("过一轮看看这条道", "w"), ("再跑几次，把奖品拿到", "t")]),
        ("在诺尔德，盖乌斯的妹妹请你找走散的马。路过没开的箱子，你怎么选？", "STORY PLAY",
         [("把马找回来再绕路", "q"), ("顺手看看附近还能找到什么", "c")]),
        ("靠近诺尔德风灵窟时，附近还有个钓鱼点。你往哪儿拐？", "PLAY",
         [("先去洞里看看", "w"), ("先试一下这儿能钓到什么", "c")]),
    ]),
    ("同伴之间", "人物访问，有需要羁绊点的前段悠米尔，也有无需消耗的舰上对话。", [
        ("悠米尔只够看几段羁绊剧情，你怎么挑人？", "BOND PLAY",
         [("选刚重逢、最想知道近况的", "s"), ("选一直最喜欢的角色", "r")]),
        ("回到诺尔德部落，你想先了解哪边的事？", "STORY PLAY",
         [("盖乌斯回到家人身边是什么样", "r"), ("附近居民现在过得怎么样", "o")]),
        ("刚登上红翼，有些同伴在不同甲板。你先去找谁？", "AIR PLAY",
         [("去舰桥听听托娃怎么安排", "q"), ("按楼层顺路看看大家在做什么", "o")]),
    ]),
    ("沿途的手册", "溪谷手册、食谱学法、学生笔记来自不同线索。", [
        ("溪谷的鱼手册刚添一笔，你会接着怎么收？", "PLAY",
         [("守着这个钓点再试几杆", "t"), ("等到下一片水域再钓", "w")]),
        ("酒馆有人教了你一道菜。回到料理菜单，你想怎么试？", "PLAY",
         [("换个队员做，看看端出什么", "i"), ("先用擅长的人做一份尝尝", "b")]),
        ("人物笔记里还有几处空着，正好又回到悠米尔。你会做什么？", "NOTE PLAY",
         [("找认识的人重新聊一轮", "o"), ("去看还没触发的羁绊剧情", "s")]),
    ]),
    ("学生与红翼", "舰上招募条件与早期遇见熟人分开。", [
        ("托娃让大家找散落各地的学生。你从哪儿找起？", "AIR PLAY",
         [("先去自己记得同学待过的城镇", "w"), ("先问可能在舰上开店的人", "y")]),
        ("贝琪在镇上的民宅里。知道她有地方落脚后，你先做什么？", "AIR NOTE PLAY",
         [("先把她的近况问完", "o"), ("问她能不能过来帮忙", "y")]),
        ("凯尔迪克的大市集能逛了，你进城先看哪儿？", "STORY PLAY",
         [("看看摊位都在卖什么", "c"), ("找找有没有以前见过的熟人", "o")]),
    ]),
    ("换装与打牌", "高可达雪道，舰内工房和确切 2F 牌局各为一种替换。", [
        ("悠米尔的雪道多开了一个难度，你先做什么？", "SNOW PLAY",
         [("马上换新道跑一轮", "w"), ("回熟悉的道，再把这一道跑顺", "t")]),
        ("船舱能调整导力机车。涂装和其他配件都可看，你先动哪儿？", "PLAY",
         [("先挑一个喜欢的涂装", "a"), ("先看看能装哪些配件", "b")]),
        ("卡雷贾斯二楼有同伴可约牌，你怎么挑牌友？", "AIR PLAY",
         [("约最想一起闲聊的人", "o"), ("上一局输了，找同一个人再来", "t")]),
    ]),
    ("路过的故事", "任务、消息和地图上的分岔，不借用后代托尔兹功能。", [
        ("木灵亭老板说安娜贝尔还没回来。此时你也能继续主线，你先做什么？", "PLAY",
         [("去溪谷看看她在哪儿", "q"), ("把眼前的集合安排走完", "s")]),
        ("悠米尔能去缆车站找站员，也能继续找同伴。你先找谁？", "PLAY",
         [("先找站员问清镇里的事", "o"), ("先去见正在等的队友", "r")]),
        ("到雷格拉姆后，城里还有圣女像可调查。什么时候去看？", "STORY PLAY",
         [("先去看像，把当地故事补上", "s"), ("先找到要会合的同伴", "q")]),
    ]),
    ("回船前后", "早期出村与后续舰桥及交换服务替换分开。", [
        ("到卡雷贾斯舰桥，你先回报委托还是选下一站？", "AIR PLAY",
         [("把已经做完的事都回报掉", "q"), ("先定去哪里，再回来补报", "w")]),
        ("在悠米尔准备出发，还剩一点空闲。你先去哪儿？", "PLAY",
         [("去溪谷旧钓点试最后一次", "c"), ("再找村里熟人说声再见", "h")]),
        ("贝琪的交换店开了，看到喜欢的雪板涂装，你会？", "AIR PLAY",
         [("现在就换上，下回滑雪用", "a"), ("留着材料，先看看有没有漏过的东西", "c")]),
    ]),
    ("黎恩回到家", "回顾故乡、最早同行者与同伴的碰面。", [
        ("黎恩回到大雪里的悠米尔，哪一部分你最记得？", "STORY PLAY",
         [("回到自家见到家人的那段", "h"), ("瑟蕾奴在雪山与他同行", "r")]),
        ("离开悠米尔再去找旧 VII 班，你最想一直看下去的是什么？", "STORY PLAY",
         [("不同同学遇到了什么", "r"), ("几个地方的局势各是怎样", "s")]),
        ("和第一批失散的同学碰面，你最在意什么？", "STORY PLAY",
         [("终于知道他们之前去了哪儿", "s"), ("他们说话做事还是原来的样子", "r")]),
    ]),
    ("认识帝国各地", "均为先接触地域即可回答，不要求晚期收集。", [
        ("到了盖乌斯的故乡诺尔德，你后来更记得哪一幕？", "STORY PLAY",
         [("他回到部落时跟家人相处", "r"), ("高原和湖边那一片风景", "w")]),
        ("第一次又走进凯尔迪克，你最先认出了什么？", "STORY PLAY",
         [("大市集和那几排摊位", "h"), ("以前在这儿认识的人", "o")]),
        ("沿雷格拉姆走到湖边时，什么最让你记住这个镇？", "STORY PLAY",
         [("湖面和镇里的气氛", "w"), ("圣女像和当地传说", "s")]),
    ]),
    ("学生各有位置", "红翼观察、开店与悠米尔休息日互为替代。", [
        ("托尔兹的学生陆续登上红翼，你最期待看到什么变化？", "AIR PLAY",
         [("再碰到一个没联系上的同学", "o"), ("多开一个能用上的舰上设施", "y")]),
        ("贝琪的交换店给你留下的印象是什么？", "AIR PLAY",
         [("熟面孔终于有自己的位置", "r"), ("能再找找以前漏掉的东西", "c")]),
        ("悠米尔那几次休息，你最愿意把时间留给什么？", "BOND PLAY",
         [("和一位同伴多相处一会儿", "r"), ("去溪谷放松一下", "h")]),
    ]),
    ("这段旅途怎么重来", "PC Kai 选项与本篇已见记录可从第一部答。", [
        ("下次从悠米尔出发找同学，你想改一改哪件事？", "STORY PLAY",
         [("在镇里多跟大家聊几句", "o"), ("挑几个上次错过的羁绊事件", "r")]),
        ("如果用《改》的高速略过模式重游一段，你更愿意在哪儿放慢？", "CLE PLAY",
         [("回家时和家人说话的地方", "h"), ("同伴见面坐下来交谈的时候", "s")]),
        ("若只能补二代笔记里的一类，你会先补哪类？", "NOTE PLAY",
         [("漏掉的同学近况", "s"), ("没钓过的鱼", "c")]),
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
            'interpretation_boundary': "依据二代《改》单人本篇的悠米尔、帝国各地与红翼，不要求一代继承存档、通关回廊或额外内容。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.sen-no-kiseki-2-kai-cle", "英雄传说：闪之轨迹II：改", ["steam-1450090"],
    "Steam Windows App 1450090，云豹娱乐《英雄传说：闪之轨迹II：改》，正式 public Build 16251088。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("《闪之轨迹II：改》Steam 标示 2021-02-24；日本当地为 2 月 25 日，由云豹娱乐独立发行。",
           "官方语言为繁中与韩文界面和字幕、日语语音，简体商店名不表示有简中界面。",
           "XSEED 发行的 The Legend of Heroes: Trails of Cold Steel II 是另一 Steam App 748490；此题包以云豹《改》的繁中语境为准。",),
)]
