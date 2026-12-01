from question_authoring import SIGNALS, pack


PREFIX = "CS1CLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 1450120 云豹 Windows 正式商品", "https://store.steampowered.com/app/1450120/?l=schinese", "official_store", "本体、日期、繁中韩文与日语语音。", "不混其他地区和后篇。"),
    reference("BUILD", "SteamDB Windows 公开构建", "https://steamdb.info/app/1450120/depots/", "community_reference", "当前 16251270。", "仅用分发索引。"),
    reference("CLE", "云豹繁中Ⅰ：改官方页", "https://www.cloudedleopardent.com/game/sen1sen2/nspc/zh/", "official_documentation", "首代角色与 Windows《改》系统。", "只用Ⅰ：改栏目。"),
    reference("OTHER", "XSEED 另一个 Steam 分发", "https://store.steampowered.com/app/538680/Trails_of_Cold_Steel/", "official_store", "同游戏不同分发的身份。", "不引用额外配音和显示技术。"),
    reference("DAY", "Falcom 初代自由行动", "https://www.falcom.co.jp/sen/system/system06.html", "official_documentation", "早晚、日历旁羁绊点、人物脸图标、托利斯塔和学院。", "用初代共通系统。"),
    reference("MINI", "Falcom 初代 Blade、钓鱼和装饰", "https://www.falcom.co.jp/sen/system/system07.html", "official_documentation", "列车 Blade、可选对手、钓鱼点、鱼获点兑换、外观配件。", "只用初代 Blade。"),
    reference("FEST", "Falcom 初代学院祭", "https://www.falcom.co.jp/sen/system/system08.html", "official_documentation", "学院祭节目、和谁一起逛、Blade、篝火和后夜祭。", "后段场景，早期题可换。"),
    reference("FIELD", "Falcom 官方初代第一章回顾", "https://www.falcom.co.jp/sen4/introduction/digest/sen1_01.html", "official_documentation", "VII 班划分、火车、凯尔迪克大市。", "位于四代官网的初代回顾栏目，只用初代事实。"),
    reference("CN", "繁中首章实玩记录", "https://sniperex168.blogspot.com/2014/10/blog-post_65.html", "firsthand_gameplay", "托娃、科蕾特、早期羁绊、旧校舍、班级料理、肯尼斯、大市集。", "只用云豹 PC 共通的剧情、地图与界面，不用实际操作。"),
    reference("PC", "云豹 Windows 繁中版实录", "https://www.bilibili.com/video/BV1kN411R7DD/", "firsthand_gameplay", "原篇学生生活、跨度、实际简繁词、图书馆和地图。", "来源为 1450120，互证原始攻略场景。"),
    reference("LIST", "Steam 首代收集实玩", "https://steamcommunity.com/sharedfiles/filedetails/?id=2442625073", "firsthand_gameplay", "初代书、旧校舍、钓鱼和料理。", "仅用休闲与交付。"),
]


SLOTS = [
    ("早上有谁能见", "在托利斯塔自由日花确实有限的点数。", [
        ("自由日第一次能花羁绊点。只剩一点时，艾略特和劳拉你想见谁？", "DAY CN",
         [("找艾略特，听他聊以后想做的音乐", "s"), ("找劳拉，认识平时少接触的同学", "o")]),
        ("到了傍晚，地图上亚莉莎和托娃都有标记。你想留时间给谁？", "DAY CN",
         [("找亚莉莎，把今天的话再聊两句", "o"), ("去见托娃，想听听学生会的事", "s")]),
        ("日历旁还留一个羁绊点，今天也有课外委托。你先去哪？", "DAY CN",
         [("去见还没单独聊过的同学", "o"), ("先到委托地点，把手头的事做掉", "q")]),
    ]),
    ("托尔兹的学生手册", "真实的旧校区、宿舍与学生会委托。", [
        ("下课要找托娃领学生手册，走廊另一头是旧校舍。你先去哪？", "CN PC",
         [("先去学生会馆把手册领了", "q"), ("先绕到旧校舍那边看看", "w")]),
        ("科蕾特丢了学生手册。你知道可以去找，她本人还在学生会馆。你先做什么？", "CN",
         [("先听她把昨天的事说清楚", "o"), ("先去主校舍看看可能落下的地方", "p")]),
        ("宿舍信箱刚拿到委托。你先看这些差事，还是出门看学校？", "DAY CN",
         [("把委托读一遍，安排先后", "y"), ("先逛托利斯塔，找些还不知道的事", "w")]),
    ]),
    ("要去旧校舍了", "用旧 VII 班本体的早期同学、地图和进度。", [
        ("旧校舍门前可以叫同学一块进去。你想先做哪项？", "CN PC",
         [("选熟悉的同学，接着看里面是什么", "r"), ("看看新同学有哪些可选，再搭个组合", "b")]),
        ("有了旧校舍的委托，主校舍里课外事情还没处理。你先去哪？", "CN DAY",
         [("先做校舍里的小委托", "q"), ("先去旧校舍看看地下", "w")]),
        ("刚看过旧校舍第一层，回学校还能找到人。你先做什么？", "CN LIST",
         [("回报学院长，把任务先收好", "q"), ("先和同行同学聊聊刚才那一趟", "o")]),
    ]),
    ("第一次坐实习列车", "在列车和农业小镇用原版场景排顺序。", [
        ("去凯尔迪克的车上，VII 班同学能陪你打 Blade。你会找谁或做什么？", "MINI FIELD",
         [("找不太熟的同学打一局", "o"), ("先不约牌，把这趟列车和对白看完", "s")]),
        ("刚到凯尔迪克，旅馆的任务和外面的大市集都在。你先去哪？", "FIELD CN",
         [("在旅馆先读实习差事", "y"), ("去集市看看这里都卖什么", "w")]),
        ("大市集有人能让你体验当一会儿商人，主要实习也要继续。你先做哪个？", "CN FIELD",
         [("去试一下商人差事，看看自己怎么选", "i"), ("先照实习的安排走", "q")]),
    ]),
    ("初代的 Blade", "明确原本小游戏、熟练进度和对手。", [
        ("列车里有几位同学可以约 Blade。你优先挑哪类对手？", "MINI DAY",
         [("找眼熟的同学，想再看看和他打牌的样子", "r"), ("换没约过的一位，听听不同的对话", "o")]),
        ("克洛在学院祭办了 Blade。手头的参观时间只够再做一项，你去哪？", "FEST MINI",
         [("去看克洛办的牌局", "t"), ("带同学去看一个社团节目", "o")]),
        ("刚打完第一局 Blade，轮到准备下车。下次机会你最想做什么？", "MINI FIELD",
         [("再找人试一局，把新规则练顺", "t"), ("先把那段实习故事看下去", "s")]),
    ]),
    ("钓鱼和兑换", "采用钓果点、托利斯塔钓点和肯尼斯。", [
        ("托利斯塔的池塘已经能钓，今天还要去见同学。你先留在哪里？", "MINI CN DAY",
         [("钓一两竿，再翻看手册", "h"), ("先去找人，想把课外对话看完", "o")]),
        ("钓果点够换东西，鱼册还缺一个种类。接下来先去哪？", "MINI CN",
         [("找肯尼斯看眼目前能换什么", "g"), ("去别的钓点再找一种鱼", "c")]),
        ("实习刚回来，托利斯塔钓点又能试了。这次你先看什么？", "CN MINI",
         [("去下竿，看能不能补没遇过的鱼", "c"), ("先逛学院，了解新一章有哪些事", "s")]),
    ]),
    ("食谱与读物", "在具体首章和收集界面决定先摆弄哪样。", [
        ("尼可拉斯刚给了料理手册，校园里还有课外事。你现在想做什么？", "CN LIST",
         [("先试一道菜，看看不同同学做成什么", "b"), ("把手册收好，按原来的安排出门", "q")]),
        ("准备拿今天做的菜去送。汤玛斯想要珍妙料理，萝德想要独门料理。你跑哪边？", "CN LIST",
         [("先去找汤玛斯，看看珍妙料理的回礼", "c"), ("找萝德，给她看看同学做的独门料理", "o")]),
        ("逛凯尔迪克大市时看到书摊，旁边还有实习要办。你先停在哪？", "CN FIELD LIST",
         [("逛书摊，想早点补本红月故事", "c"), ("先把实习办完，晚一点再回来", "q")]),
    ]),
    ("学院里选一件", "用初代的外观、学院活动而非别代玩法。", [
        ("服装栏可以装个小配件，黎恩还赶着出宿舍。你会怎么安排？", "MINI CN",
         [("换个配件看看制服的样子", "a"), ("沿用原来外观，先做今天的事", "q")]),
        ("学院祭能挑一位同学陪你看节目。你想找谁去？", "FEST DAY",
         [("找最熟的那位，一起看喜欢的摊位", "r"), ("邀此前很少单独相处的人", "o")]),
        ("旧校舍入口附近还能找熟人，校园里也还有别的课外活动。你去哪？", "DAY CN",
         [("去找平常最愿意聊的那个人", "o"), ("沿地图再去一个没认真逛过的地方", "w")]),
    ]),
    ("穿红校服的同学", "回忆初代开学、学生与托尔兹。", [
        ("回想第一次穿着红校服被带到旧校舍，你最记得哪一幕？", "PC CN CLE",
         [("发现这几个人竟会在同一个班", "o"), ("旧校舍让平常的开学变得不寻常", "w")]),
        ("最早跟艾略特、劳拉或马奇亚斯见面时，你留下的是什么？", "DAY CN CLE",
         [("后来有空听到他们各自想做什么", "s"), ("和他们在班里很不一样的那种气质", "r")]),
        ("想起托娃最开始给黎恩学生手册的事，你更想记住什么？", "CN PC",
         [("初来学院，有位前辈给他帮忙", "o"), ("手册打开后，学校的生活慢慢排开", "y")]),
    ]),
    ("课外小小的发现", "用初代的暮色、料理和城镇互证。", [
        ("回想在托利斯塔度过的自由日，最愿意留下哪一站？", "MINI CN DAY",
         [("去池塘看水和鱼的那阵", "h"), ("跟着头像标记遇到没聊过的同学", "o")]),
        ("第一次拿不同同学来做同一份菜，你更有感觉的是哪样？", "CN LIST",
         [("结果和原来不一样，想再试别人", "i"), ("终于把自己想要的料理收进手册", "c")]),
        ("凯尔迪克大市出现以后，你更想再看哪一种景象？", "CN FIELD",
         [("成排摊位和第一次走进镇里的声音", "a"), ("同学各有分工，学着把实习做下去", "o")]),
    ]),
    ("从学校到实习地", "用地图、列车与队伍记忆答真实体验。", [
        ("回想特别实习刚开始，你最记得哪个变化？", "FIELD CLE",
         [("从制服和教室走到真实热闹的镇子", "w"), ("同学分组后，开始认识各自的样子", "o")]),
        ("回忆那趟列车，什么更容易让你想到初代？", "FIELD MINI",
         [("打 Blade 时同伴坐在对面的气氛", "o"), ("窗外经过的地方和下一站带来的期待", "a")]),
        ("旧校舍越往下走，哪种满足更像你自己？", "CN LIST PC",
         [("一层层把未见过的地方打开", "w"), ("看身边同学的组合逐渐用得顺", "g")]),
    ]),
    ("以后最想回校哪天", "比较真实的阶段回忆与重玩目标。", [
        ("学院祭后夜篝火亮起来时，哪一点最愿意再看？", "FEST",
         [("黎恩能跟谁走在一起的那小段", "s"), ("夜色和灯火把校园换了个样", "a")]),
        ("再开初代，你会回到哪一种课外生活？", "DAY CN MINI",
         [("重新安排羁绊，多看平时没选的人", "o"), ("把钓点和食谱走一回，多补几页", "c")]),
        ("如果只能重看一段实习前的闲暇，你选哪一处？", "FIELD MINI DAY",
         [("在列车上和一位同学多打一次牌", "o"), ("回托利斯塔看看那天没逛的角落", "w")]),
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
            'interpretation_boundary': "用游戏内同学、课外活动和探索的取舍了解游玩偏好。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.sen-no-kiseki-1-kai-cle", "英雄传说：闪之轨迹I：改", ["steam-1450120"],
    "Steam 1450120，云豹 Windows 的《闪之轨迹Ⅰ：改 -Thors Military Academy 1204-》。旧 VII 班、托利斯塔、旧校舍、凯尔迪克和学院祭。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam Windows 初代《改》，公开 build 16251270（2024-10-31），商店标 2021-02-07（云豹发售 2 月 8 日亚洲时区）。支持繁中、韩文文字及日语语音，无简中客户端。",
           "XSEED/Marvelous 的同作 538680 不同分发，不使用其独占 UI 或名称。初代 Blade 卡牌不是三代 VM。",
           "学院祭及后夜祭是终章内容，三个相关题位均留早期校园或实习的可答场景。",),
)]
