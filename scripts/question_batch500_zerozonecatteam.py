"""零域都市：猫娘编队 Steam 5123550 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("ZEROZONECATTEAM500_" + key, name, url, 'firsthand_gameplay' if key != 'store' else 'official_product', note,
                 "Zeroframe Works《零域都市：猫娘编队》（零域都市：貓娘編隊）Steam 5123550，2026 年 9 月发行的原生 Windows 本体。Steam 简中商品介绍提到《猫之城》，题库只按本 App 确认的内容、模式和角色编写，不把其他发行商、手机或其他 Steam 版本当同一账号。限普通剧情、生活、虚拟牌库与界面。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "Zeroframe Works Steam 简中正式本体",
            "https://store.steampowered.com/app/5123550/?l=schinese",
            "新海市调查官、动态漫画和语音、昼夜、猫屋、钓鱼、深渊、养成、角色合卡与官方 Windows 发行。"),
    _source("play", "同 App Steam 玩家实玩反馈",
            "https://steamcommunity.com/app/5123550/discussions/0/592943200279281268/?l=schinese",
            "实玩者核实回合制、系统自动配置、日常任务、养成与队伍；不用于推荐任何付费。"),
    _source("feiti", "Steam 原生本体截图：非天（3808616429）",
            "https://images.steamusercontent.com/ugc/15900160480874364118/2B796C5AB68D087E39E7C53D69264F0F5B9CAA84/",
            "非天·自由轮滑、单攻、红色情绪、方波，背景有 BAKER 灯牌；点击屏幕继续。"),
    _source("rafael", "Steam 原生本体截图：拉斐尔（3808712029）",
            "https://images.steamusercontent.com/ugc/15798908953179021764/3E715ADFADAAF0CF80B96F57D18E9F076F0F2C85/",
            "拉斐尔·幸福时光、增益、蓝色情绪、三相，身后有几只猫与室内植物。"),
    _source("ai", "Steam 原生本体截图：艾可（3808616515）",
            "https://images.steamusercontent.com/ugc/11302379346257564176/FF2E0340F4FFADCE76E4821DC9176E91ABD5A784/",
            "艾可·电音骑士、减益、红色情绪、三相，可见电子器物和背景。"),
    _source("anya", "Steam 原生本体截图：安雅（3808616927）",
            "https://images.steamusercontent.com/ugc/10232584977309546534/CDB82EA1F4D258840A0B4B960F83EF8DDD418D9D/",
            "安雅·长夜冰冕、防护、绿色情绪、三相，蓝白月弧背景。"),
    _source("terris", "Steam 原生本体截图：特莉丝（3808712006）",
            "https://images.steamusercontent.com/ugc/15202952452128186853/775B7D0DD8747108AC8BDF5DC36F6DF818B6F8C8/",
            "特莉丝·恬静时刻、治愈、蓝色情绪、三相、白色雨伞与背景板。"),
    _source("yun", "Steam 原生本体截图：云沛（3809336418）",
            "https://images.steamusercontent.com/ugc/10124610959678288825/0C5D2E3ED85866AE0C272B25225B6B5F302A913F/",
            "云沛·夕雪晚照、单攻、红色情绪、星流，红伞和云纹背景。"),
    _source("true", "Steam 原生本体截图：真心（3808616648）",
            "https://images.steamusercontent.com/ugc/18100207101936574320/72C1DB1383031E85117A5B8C9F73C6AA9DD4CD3A/",
            "真心·青之回旋、单攻、红色情绪、方波，足球和星形装饰。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["ZEROZONECATTEAM500_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': "Steam 简中商品介绍提到《猫之城》，题库只按本 App 确认的内容、模式和角色编写，不把其他发行商、手机或其他 Steam 版本当同一账号。限普通剧情、生活、虚拟牌库与界面。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "zerozonecatteam500", "零域都市：猫娘编队", ["steam-5123550"],
    "Zeroframe Works《零域都市：猫娘编队》（零域都市：貓娘編隊）Steam 5123550，2026 年 9 月发行的原生 Windows 本体。",
    [
        _slot(1, "决定在新海市先跟进哪种活动", [
            ("first-module",
             "刚回新海市，你先接着看主线还是做日常？", "store play",
             [("接着主线，看调查员又碰到谁", "s"), ("把日常任务和当前进度弄清楚", "q")]),
            ("city-or-catroom",
             "白天城里能探索，你先出门还是先去猫屋？", "store",
             [("先去城里，看新海市有什么可逛", "w"), ("先去猫屋，看看养着的同伴", "h")]),
            ("night-route",
             "主线之外，你想看看夜间猫灵，还是先去钓鱼？", "store",
             [("想看看夜间猫灵会有什么不同", "w"), ("先去钓鱼，给这次上线留点清静", "h")]),
        ]),
        _slot(2, "在编队前选一个重心", [
            ("auto-or-hand",
             "打开编队，系统能配人，你会用自动还是自己选？", "play store",
             [("先用自动，省下时间继续玩", "q"), ("自己选，想试已有角色的组合", "b")]),
            ("shield-or-heal",
             "编队缺一个位置，安雅和特莉丝都在，你带谁？", "anya terris",
             [("安雅，想看看防护位能怎样接上队伍", "b"), ("特莉丝，我想试治愈型的搭法", "i")]),
            ("buff-or-debuff",
             "拉斐尔和艾可都能上，你这轮想试谁的定位？", "rafael ai",
             [("拉斐尔，想试增强同伴的路", "b"), ("艾可，第一次试减益会怎么改变牌面", "i")]),
        ]),
        _slot(3, "根据角色卡面的细节行动", [
            ("roller-show",
             "非天的自由轮滑卡一出现，你会看街景还是标签？", "feiti",
             [("先看看灯牌和街角的设计", "a"), ("先看单攻和红色情绪这些字段", "b")]),
            ("red-variant",
             "都是红色情绪的单攻位，你先试云沛还是真心？", "yun true",
             [("云沛，想试试星流那类角色", "i"), ("真心，想接上我手里的方波角色", "b")]),
            ("blue-role",
             "看到两张蓝色情绪卡，你会怎么选进队？", "rafael terris",
             [("选拉斐尔的增益，让队伍变化多点", "i"), ("选特莉丝的治愈，让这套好照顾", "b")]),
        ]),
        _slot(4, "把一次可用的牌面机会用在现在或稍后", [
            ("electronic-merge",
             "一轮里凑到两张电音骑士牌，你会现在合还是先留？", "store ai",
             [("现在合，看看上星后效果怎么变", "f"), ("先分开放着，留着处理眼前局面", "b")]),
            ("same-attr-play",
             "同色情绪的牌能合星也能先出，你选哪一种？", "store play",
             [("合成一张，想试高星牌的变化", "i"), ("先用其中一张，按现在的安排走", "q")]),
            ("form-change",
             "看到能切猫灵形态的提示，你会马上试一次吗？", "store",
             [("试，想看看角色换形态以后怎样", "w"), ("维持熟悉的状态，把这一轮继续下去", "t")]),
        ]),
        _slot(5, "在养成过程选择一种具体投入", [
            ("unlocked-fragments",
             "攒齐角色碎片时，你先去突破还是回去编队？", "store play",
             [("去突破，看解锁的新形态", "g"), ("先回队伍，继续把当前阵容用顺", "t")]),
            ("equipment-or-story",
             "手里的养成材料能用了，你先看武装还是接着推主线？", "store",
             [("看装备锻造，补最常用的搭配", "b"), ("继续剧情，想看调查走到哪里", "s")]),
            ("favorite-vs-new",
             "新角色出来后，你会把它换进队，还是先养常用角色？", "store feiti true play",
             [("试新角色，看看能不能组出另一套", "i"), ("继续养已经习惯的角色", "g")]),
        ]),
        _slot(6, "给猫屋、休闲或随机探索留出当下时间", [
            ("catroom-story",
             "猫屋里能继续互动，你想先听角色聊一段吗？", "store",
             [("留下来聊聊，想知道角色的日常", "r"), ("先出门，把这轮想做的事接着做", "q")]),
            ("go-fishing",
             "主线读到一个告一段落的地方，你想去钓鱼还是继续读？", "store",
             [("去钓鱼，想先换个玩法歇一歇", "h"), ("继续读，想知道故事接下来怎么走", "s")]),
            ("deep-random",
             "深渊随机迷宫开放后，你先试一轮还是先研究小队？", "store play",
             [("先进去，看看这回随机到什么", "w"), ("先把队伍重新看一遍", "b")]),
        ]),
        _slot(7, "主动决定怎么看剧情或角色展示", [
            ("comic-or-voice",
             "动态漫画放出来时，你想先看分镜还是听完对白？", "store",
             [("先看分镜，想知道画面怎么跳转", "a"), ("等对白说完，先把这段听懂", "s")]),
            ("rafael-stage",
             "拉斐尔亮相时，你会看完画面还是接着编队？", "rafael",
             [("停下来，看猫、植物和前面的名字", "a"), ("接着走，去看它在编队里用起来怎样", "q")]),
            ("electric-label",
             "艾可的电音骑士卡翻出来，你会先读定位还是看看配色？", "ai",
             [("先读减益和红色情绪标签", "b"), ("先看电子背景和卡面颜色", "a")]),
        ]),
        _slot(8, "选择下一段更想深入的游戏内容", [
            ("ladder-or-abyss",
             "竞技场和深渊都开放后，你今天要去哪边？", "store",
             [("竞技场，想看看这套阵容进度", "k"), ("深渊，想看看随机到的新路线", "w")]),
            ("daily-priority",
             "日常还没做完，你会补齐还是先去推进新海市主线？", "play store",
             [("补齐，给这次上线一个明确收尾", "q"), ("接主线，下一段故事更想先看", "s")]),
            ("rebuild-for-anya",
             "用惯了安雅，你这次围她编队还是换个重心？", "anya play store",
             [("围着现有安雅调整，把队伍拼顺", "b"), ("改练没试过的一位，看看另种反馈", "i")]),
        ]),
        _slot(9, "回想新海市最留在自己脑中的东西", [
            ("city-color-memory",
             "回想新海市，你记的是霓虹街角还是调查故事？", "store feiti",
             [("那条街一亮灯就能认出来", "a"), ("调查官第一次发现事情不寻常", "s")]),
            ("spoken-memory",
             "动态漫画和全语音里，你比较常记住哪一种？", "store",
             [("画面分格时的停顿和转折", "a"), ("角色说话的语气和当时的意思", "r")]),
            ("day-night-memory",
             "回想新海市从白天过到夜里，你更在意哪一面？", "store",
             [("场景气氛真的像变了一座城", "a"), ("多了可以试的猫灵玩法", "w")]),
        ]),
        _slot(10, "回看编队和合牌什么时候令人满意", [
            ("merge-memory",
             "电音骑士合星时，你最记得什么变化？", "store ai",
             [("牌一升级，游戏立刻有明显反馈", "f"), ("发现艾可终于接上我别的角色", "b")]),
            ("attachment-memory",
             "看角色卡面时，颜色和定位你更记得哪项？", "ai rafael anya",
             [("记得颜色，下一次翻牌一眼就能认", "a"), ("记得定位，能很快想起队伍缺什么", "b")]),
            ("initial-team-memory",
             "第一次编成常用队伍，你觉得哪件事更有成就？", "store play",
             [("本来不搭的几个位置终于接起了", "b"), ("终于把喜欢的角色放到一起", "r")]),
        ]),
        _slot(11, "回看普通角色卡面最容易记住的东西", [
            ("felicity-frame-memory",
             "想起拉斐尔·幸福时光，你记得猫还是增益标签？", "rafael",
             [("角色旁边几只猫那一格", "a"), ("当时想把增益加入队伍", "b")]),
            ("contrast-pair-memory",
             "想起安雅和特莉丝，你留意的是色调还是定位差别？", "anya terris",
             [("冰蓝和白伞各有气氛", "a"), ("防护和治愈带来两种编法", "b")]),
            ("red-two-card-memory",
             "想起云沛和真心的两张红卡，你先记得什么？", "yun true",
             [("红伞、足球和两种完全不同的画面", "a"), ("同样红色单攻，也有不同标签", "y")]),
        ]),
        _slot(12, "回想主线旁之外最想继续的生活玩法", [
            ("fishing-memory",
             "钓过鱼以后，你想到新海市会记得哪一面？", "store",
             [("有地方可以停下来待一会儿", "h"), ("还有别的角落值得去看看", "w")]),
            ("catroom-memory",
             "想起在猫屋那段，你最想留住什么？", "store",
             [("认识一位角色故事里的平常一面", "r"), ("游戏里有一处能慢慢待着的空间", "h")]),
            ("depth-memory",
             "回想深渊的随机路线，你更喜欢发现还是重编？", "store",
             [("发现一条跟上次不一样的路", "w"), ("遇到变化，重新想这队怎样配", "b")]),
        ]),
    ],
    SOURCES,
)]
