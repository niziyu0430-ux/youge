from question_authoring import SIGNALS, pack


PREFIX = "YSIXCLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜伊苏IX 怪人之夜 云豹 Windows", "https://store.steampowered.com/app/1732330/IX/?l=schinese", "official_store", "Windows、云豹、语言、主城巴尔铎克和单人正篇。", "App 1732330"),
    reference("REL", "云豹娱乐｜伊苏IX Steam 发行公告", "https://www.cloudedleopardent.com/zh-hant/news/35/", "official_documentation", "2022 年云豹独立 PC 分发、语言和城市玩法。", "该 Steam 商品"),
    reference("GIFT", "云豹娱乐｜伊苏IX 异能动作", "https://www.cloudedleopardent.com/game/ys9/zh/system/", "official_documentation", "白猫天空散步、绯王之道、猛禽之翼及第三只眼等游戏内幻想动作。", "只使用移动和探索"),
    reference("COOP", "云豹娱乐｜伊苏IX 协力者及城市收集", "https://www.cloudedleopardent.com/game/ys9/zh/system/cooperators.html", "official_documentation", "协力者、商店希露爱特、报告地图、花瓣交玛格丽特和涂鸦交巴朗。", "单人游戏菜单"),
    reference("CHAR", "云豹娱乐｜伊苏IX 角色", "https://www.cloudedleopardent.com/game/ys9/zh/characters/", "official_documentation", "亚特鲁、多奇、白猫、人偶和丹迪莱恩伙伴。", "本篇角色"),
    reference("EARLY", "游民星空｜伊苏9 第二部正门大街与中央区实玩", "https://www.gamersky.com/handbook/202105/1385888_7.shtml", "firsthand_gameplay", "早段花瓣、暂不能到的宝箱与涂鸦、班德尔顿商会和梅尔修女接收料理。", "以云豹相同区域内容为前提"),
    reference("TAV", "游民星空｜伊苏9 第四部丹迪莱恩实玩", "https://www.gamersky.com/handbook/202105/1385888_20.shtml", "firsthand_gameplay", "商店、巴朗、现成与新料理，丹迪莱恩发展。", "只取正式本体"),
    reference("PLAY", "娱乐计程车｜伊苏IX 繁中章节记录", "https://www.entertainment14.net/blog/post/110973779-%E4%BC%8A%E8%98%87-9-monstrum-nox-%E5%85%A8%E6%94%AF%E7%B7%9A%E4%BB%BB%E5%8B%99%E8%88%87%E5%AF%B6%E7%AE%B1%E6%94%B6%E9%9B%86%E5%9C%96%E6%96%87%E6%94%BB%E7%95%A5", "firsthand_gameplay", "丹迪莱恩、白猫的忧郁、礼物和各类城区收集章节。", "对应繁中本篇"),
    reference("BUILD", "SteamDB｜1732330 Windows public", "https://steamdb.info/app/1732330/depots/", "community_reference", "Windows public 8093888。", "只用于版本"),
]


SLOTS = [
    ("第一次逛巴尔铎克", "正门大街、商会和休息据点三处各为独立选取。", [
        ("正门大街刚能逛，花瓣和剧情标记都在附近。你先去哪儿？", "EARLY COOP",
         [("先看看街边还能捡到什么", "c"), ("按剧情标记找等着的人", "q")]),
        ("走到班德尔顿商会，隔壁就是大圣堂。你先逛哪边？", "EARLY",
         [("先看看商会卖什么", "y"), ("先去大圣堂和修女聊聊", "o")]),
        ("回丹迪莱恩前还在城区里。你会多看一段吗？", "PLAY COOP",
         [("走一段没认过的小街，再回酒馆", "w"), ("直接回去看看伙伴有没新话", "r")]),
    ]),
    ("白猫的天空散步", "三类可幻想活动：蹬墙、绯红移动及初次屋顶探索。", [
        ("白猫的「天空散步」刚学会，你想在哪里试？", "GIFT EARLY",
         [("找眼前能跑到顶的墙，练熟那一下", "t"), ("去以前很想上去的屋顶看看", "w")]),
        ("看到能用「绯王之道」到达的点。你怎么选？", "GIFT PLAY",
         [("过去看看平时走不到的高处", "w"), ("继续按地面街道走，找熟悉的目标", "q")]),
        ("靠白猫到了街道上方。你会先回看地图，还是沿屋顶继续？", "GIFT EARLY",
         [("先对地图认一下自己在何处", "p"), ("沿着屋顶看看还连着哪边", "w")]),
    ]),
    ("沿街顺手捡不捡", "花瓣可捡，未解锁涂鸦路线和黑暗藏道是不同事件。", [
        ("在正门大街看到碧蓝花瓣，你会改变原来的路线吗？", "EARLY COOP",
         [("顺路去把它捡起来", "c"), ("先办眼前的事，回程再捡", "q")]),
        ("涂鸦看得见但还够不着，你会怎么处理？", "EARLY COOP",
         [("换条路，从别处找能过去的地方", "p"), ("先记住这边，等异能更多再回", "y")]),
        ("第三只眼看到原来没发现的通路，你会现在去吗？", "GIFT PLAY",
         [("先看看通到哪儿", "w"), ("等手上的事做完再回头查", "q")]),
    ]),
    ("丹迪莱恩的人", "回据点确切伙伴对话、商店和送礼来自不同解锁。", [
        ("丹迪莱恩这章多了几位同伴。你回去先干什么？", "COOP PLAY",
         [("逐个聊聊，看看他们如今做什么", "o"), ("先看这次多出来的设施", "y")]),
        ("希露爱特能代买你去过的店里的货。你这趟在哪儿买？", "COOP TAV",
         [("在丹迪莱恩一次买齐", "y"), ("自己回那家店看看", "w")]),
        ("买到适合白猫的花帽饰。你会现在回酒馆送吗？", "PLAY CHAR",
         [("现在去，想看看她怎么回话", "r"), ("先收起来，等事情办完再一起回去", "q")]),
    ]),
    ("给梅尔修女留哪道菜", "大圣堂捐赠和酒馆料理均为虚构操作，没有现实配方。", [
        ("梅尔修女开始收料理，一道菜手里只剩一份。你会怎么用？", "EARLY TAV",
         [("带去大圣堂先捐这份", "o"), ("先留下，下次有多的再捐", "y")]),
        ("丹迪莱恩现在可以买做好的料理。你先挑哪份？", "TAV PLAY",
         [("先看看缺哪一种没买过", "c"), ("留下米拉，等真的用得上再来", "y")]),
        ("大圣堂这次想再逛一遍。你会先去找谁或看哪儿？", "EARLY",
         [("跟梅尔修女聊聊最近收到的东西", "o"), ("先看看建筑里没留心的角落", "w")]),
    ]),
    ("向谁回报", "花瓣、地图与涂鸦各自有明确对象。", [
        ("玛格丽特可以收你捡的花瓣。你打算什么时候交？", "COOP EARLY",
         [("这趟就给她，看看会说什么", "o"), ("再多收一点，下次一起交", "c")]),
        ("市街调查数据多了一段。你会马上去回报地图吗？", "COOP PLAY",
         [("顺路就交，看看这一趟进展", "q"), ("把新开的街道也走完再交", "w")]),
        ("找到好几处涂鸦了。见到巴朗时你先做什么？", "COOP TAV",
         [("先回报，看看有没凑到一档奖励", "c"), ("先问问这里的人怎么看这些画", "o")]),
    ]),
    ("能看见更远的地方", "空中滑翔、早期跃高与低处步行的眼下取舍。", [
        ("学会「猛禽之翼」后，看到一片没从高处看过的街区。你怎么走？", "GIFT PLAY",
         [("从高处慢慢滑过去看整片街", "w"), ("沿自己认得的路走，先到目的地", "q")]),
        ("拿到了第一次在空中移动的异能，你想先怎么试？", "GIFT STORE",
         [("先朝已经看清楚的标记练一遍", "t"), ("找个之前够不着的高处试试", "w")]),
        ("经过市里的上坡，有人可聊，也能接着去看新景点。你先去哪儿？", "COOP PLAY",
         [("先和路过的居民打招呼", "o"), ("先走到新景点，把地图开出来", "w")]),
    ]),
    ("一趟还剩一点时间", "委托告示、花瓣交付和酒馆回归均可捎带。", [
        ("要离开酒馆时看到新委托。你会先看板子还是直接出发？", "COOP PLAY",
         [("先读完，看看能不能顺路做", "q"), ("先去原本想走的地区，晚点再接", "w")]),
        ("知道街边还有一瓣没捡；眼前也能回去找同伴。你先做什么？", "EARLY PLAY",
         [("多走一段，把那瓣也捡上", "c"), ("去酒馆看这次同伴说什么", "r")]),
        ("拿到用异能才能到的第一个宝箱。你会现在把这一带多走一圈吗？", "GIFT EARLY",
         [("绕绕看，附近可能还有别的", "w"), ("先回主线，改天再过来看", "q")]),
    ]),
    ("不同面孔的怪人", "白猫公私两面和游戏据点、主线开头。", [
        ("看完「白猫的忧郁」前段，你最记得她哪一面？", "CHAR PLAY",
         [("在城里用异能跑上屋顶的时候", "w"), ("到了酒馆和大家相处时", "r")]),
        ("亚特鲁变成怪人之后，你更想顺着哪边看？", "STORE CHAR",
         [("他自己身上到底变了什么", "s"), ("他会怎么跟其他怪人来往", "r")]),
        ("早些时候见到多奇和亚特鲁，你更记得哪部分？", "CHAR PLAY",
         [("老朋友相互搭句话就知道该做什么", "h"), ("那座城会让这两人碰到哪些新的人", "o")]),
    ]),
    ("巴尔铎克的空间", "从街、屋顶和旧城地标都能早期作答。", [
        ("头一次从高处看巴尔铎克，哪一点让你印象最深？", "GIFT EARLY",
         [("原来常走的城市还能从另一层看", "w"), ("看到下面没留意的角落和宝物", "c")]),
        ("回想中央区，你更愿意再看大圣堂还是商会？", "EARLY",
         [("大圣堂，想回去听听里面的人", "o"), ("商会，想看看人来人往的生活", "h")]),
        ("碰到以前不能上去、现在能到的屋顶，你最记得什么？", "GIFT EARLY",
         [("原来异能真的改变了路怎么走", "p"), ("平常街景换个角度很好看", "a")]),
    ]),
    ("城市里愿意做的小事", "三种收集之一或真正交互回忆，至少都能从主城开篇出现。", [
        ("如果回去逛街只挑一种收集，你先补哪样？", "COOP EARLY",
         [("补没捡到的碧蓝花瓣", "c"), ("去认几面墙上留下的涂鸦", "s")]),
        ("回丹迪莱恩的那些小停留，你最想反复做什么？", "COOP PLAY",
         [("找跑出来的新同伴聊聊", "o"), ("看添上的商店和设施", "y")]),
        ("向玛格丽特交过花瓣后，你印象最深的是？", "COOP EARLY",
         [("她见到不同数量的反应", "r"), ("自己一趟趟把街区填起来", "g")]),
    ]),
    ("重逛主城为了什么", "首幕、白猫和后段第三眼皆有独有实际内容。", [
        ("如果再从正门大街出发，你最想补哪件事？", "EARLY PLAY",
         [("回头看看还没去过的城区小路", "w"), ("把以前在酒馆没聊完的人找齐", "o")]),
        ("第三只眼照出藏起来的东西时，哪种感觉更好？", "GIFT COOP",
         [("原本只见一面墙，居然有路线", "p"), ("把缺的宝箱找回来", "c")]),
        ("回想这作在城里也能用异能，你最愿意再试哪里？", "STORE GIFT",
         [("熟街重新找一个能登的高点", "w"), ("从能跳的地方反复试，练得顺些", "t")]),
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
            'interpretation_boundary': "以巴尔铎克的奇幻异能、丹迪莱恩同伴、料理捐赠和城市收集为主，不要求额外道具包或后段通关。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.ys-ix-monstrum-nox-cle", "伊苏IX -怪人之夜-", ["steam-1732330"],
    "Steam Windows App 1732330，Nihon Falcom 开发、云豹娱乐发行《伊苏IX -怪人之夜-》，正式 public Build 8093888。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 发行日期显示 2022-01-19，云豹东亚公告为 2022-01-20，繁中、韩文界面和字幕，日配。",
           "同作 NIS America Windows《Ys IX: Monstrum Nox》App 1351630 为另一地区分发。此题包使用云豹作品与中文术语。",
           "晚期异能、涂鸦兑换事件都留有正门大街、丹迪莱恩或早段的可选情况。",),
)]
