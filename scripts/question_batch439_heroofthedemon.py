from question_authoring import SIGNALS, pack


PREFIX = "DEMONHER"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "OTAKU Plan 中文 Steam 正式本体", "https://store.steampowered.com/app/1572330/Hero_of_the_Demon/?l=schinese", "official_store", "简中 Windows、蓝发新人、神秘声音、魔王复活、猫娘/狐娘/精灵、技能领悟、眼镜和招募。", "Steam 原生正式版"),
    reference("PUB", "OTAKU Plan 原生发行页", "https://otaku-plan.com/en/hero-of-the-demon/", "official_documentation", "确切英文名、开发者和 Windows 发行，同一作品角色及冒险。", "出版商同一正式作品，仅引用本体交集"),
    reference("PLAY", "简中 PC 玩家实玩及记录", "https://steamcommunity.com/app/1572330/reviews/?browsefilter=toprated&filterLanguage=schinese", "firsthand_gameplay", "初代飞鸟等实际体验：教堂彩窗、村民、具条件的结局后隐藏区、野外箱子、普通魔物对话自取名、勋章、魔物及角色差别。", "2021 Steam 本体；只取不依赖额外内容的系统"),
    reference("REVIEW", "中文玩法说明与实玩", "https://store.steampowered.com/app/1572330/_/?curator_clanid=34587005&l=schinese", "firsthand_gameplay", "地图可见魔物、顿悟提示保留技能、箱子与随机物品、普通魔物可对话换物或招募、基础人物表现。", "简中 Steam 玩家"),
    reference("ENG", "本体玩家的普通遭遇沟通", "https://store.steampowered.com/app/1572330/_/?curator_clanid=30950813&l=english", "firsthand_gameplay", "Steam 玩家独立确认协商、奖励、和平收场与招募。", "同一 Windows 本体"),
    reference("BUILD", "Steam Windows 内容分支", "https://steamdb.info/app/1572330/depots/", "community_reference", "原生 Windows 正式应用及 public 7164093，非系列其他独立商品。", "Steam 7164093"),
]


SLOTS = [
    ("蓝发冒险者启程", "班底世界观明确为神秘声音和魔王二百年后复活。", [
        ("蓝发冒险者刚听到神秘声音，你先记住什么？", "STORE PUB",
         [("它怎么知道该找上这个新人", "p"), ("魔王复活后村镇会发生什么", "s")]),
        ("开头知道魔王隔了二百年才回来，你接着想看谁？", "STORE",
         [("先看接受邀请的蓝发冒险者", "r"), ("看看魔族里接下来会出现谁", "w")]),
        ("刚能在村镇里走动，你会先找什么？", "PLAY REVIEW",
         [("找几个村民聊，听听有没有线索", "r"), ("先认认出村和买补给的地方", "y")]),
    ]),
    ("能避开的游戏内遭遇", "地图上魔物可见，避开用概念不写现实行动。", [
        ("地图里看见魔物在走，你会主动停一场吗？", "REVIEW PLAY",
         [("停一下，想看看是不是能招同伴", "o"), ("继续探路，先找这一带的宝箱", "w")]),
        ("有路能直接去下一处，你还想多遇一场吗？", "REVIEW PLAY",
         [("多走一场，看看能不能顿悟", "g"), ("不加场，想先知道主线变到了哪", "q")]),
        ("刚碰到第一只不认识的普通魔物，你最想知道什么？", "STORE REVIEW",
         [("它会带来哪种队伍效果", "b"), ("它能不能从对手变成同伴", "o")]),
    ]),
    ("对话结局和取名", "实装普通魔物交涉、取名和道具，不假设每次能作出某个结果。", [
        ("普通魔物能沟通，你更愿意先问什么？", "PLAY REVIEW ENG",
         [("问它要不要成为同伴", "o"), ("看看这次会不会拿到道具", "c")]),
        ("哥布林加入后能自己取名，你怎么取？", "PLAY",
         [("改一个一眼就认得出来的名字", "r"), ("留它本来的称呼，方便认种类", "y")]),
        ("普通魔物有机会加入，但队伍已顺手。你还会试着招吗？", "STORE ENG",
         [("会，想看看跟旧同伴有什么差别", "i"), ("先用现有队伍，再往前走走", "t")]),
    ]),
    ("顿悟不是商店买技能", "低动作风险且游戏独有的随机限时输入及技能保留。", [
        ("蓝发主角跳出顿悟提示，你会盯紧吗？", "REVIEW PLAY",
         [("盯着，想把这次新技能留下", "g"), ("这回顺着原来的节奏玩，机会下次还有", "t")]),
        ("第一次没接上顿悟提示，下一场你怎么做？", "REVIEW PLAY",
         [("找普通遭遇再试，练读这个提示", "t"), ("接着走剧情，出现时再试", "s")]),
        ("刚领悟一个新技能，你最想怎么试？", "STORE REVIEW",
         [("下一次就换上，看看它的反馈", "i"), ("先看跟常用的技能能不能配", "b")]),
    ]),
    ("猫娘、狐娘和精灵", "只取角色阵容、场景功能与恢复能力。", [
        ("见到猫娘伙伴能补生命，你会一直带着她吗？", "PLAY REVIEW",
         [("会，想让常用队伍走得稳些", "y"), ("也轮换其他伙伴，想看看各自有啥", "o")]),
        ("同时有猫娘和狐娘，两位都想试。你先选谁？", "STORE PLAY",
         [("跟着第一位熟悉的伙伴多走一段", "r"), ("让刚加入的先走，看看有何不同", "i")]),
        ("猫娘能帮忙处理游戏里的地图障碍，你会折回吗？", "PLAY",
         [("会，想看看原先没到的地方", "w"), ("先留在这条主路，空下来再回", "q")]),
    ]),
    ("勋章和箱子里的东西", "角色与魔物勋章、有随机物品和可能的路程选择。", [
        ("魔物同伴新拿到勋章，你先按什么挑？", "PLAY REVIEW",
         [("看能给它补哪项属性", "y"), ("看会不会加原来没用过的技能", "b")]),
        ("野外宝箱在主路外，你会绕一下吗？", "PLAY REVIEW",
         [("会，里面的装备每次不一定一样", "c"), ("直接走，想快点看下一段剧情", "q")]),
        ("拿到属性更高的勋章，旧勋章技能更熟。换吗？", "PLAY",
         [("试新属性，看能不能让这只好用些", "g"), ("先保留熟悉的技能组合", "t")]),
    ]),
    ("眼镜和立绘的体验", "官方确认眼镜开关；旅馆只写暂停与村镇切换。", [
        ("给当前角色试眼镜，你怎么看效果？", "STORE PLAY",
         [("开关试一下，挑更合她的那种", "a"), ("保持原样，先跟她继续走剧情", "r")]),
        ("同伴立绘换了表情，你先多看什么？", "PLAY REVIEW",
         [("她为什么说到这儿表情变了", "r"), ("这个表情的画法本身是不是好看", "a")]),
        ("进了有旅馆和商店的村镇，你先去哪边？", "PLAY REVIEW",
         [("先在旅馆歇一歇再想", "h"), ("先去商店看看有什么新物品", "q")]),
    ]),
    ("教堂、隐藏路和普通村民", "保留不涉及暗号的隐藏和前期可看街镇。", [
        ("第一次进教堂，看见成排彩窗。你会怎么逛？", "PLAY",
         [("靠近看看有没有能互动的", "w"), ("先确认村里有没有人能指方向", "r")]),
        ("主线已经指了路，路边的村民你还会去聊吗？", "PLAY REVIEW",
         [("会，有人的话会提到隐藏物品", "w"), ("先按眼前的任务把前路打开", "q")]),
        ("结局后还能继续走，你先找什么？", "PLAY",
         [("回先前见过妖精石头的地方找新路", "w"), ("再整理喜欢的魔物队伍，用它重走旧路", "b")]),
    ]),
    ("回想普通魔物进队", "不添加剧情人设，比较相识和阵容。", [
        ("普通魔物第一次愿意跟你走，你最记得什么？", "STORE PLAY ENG",
         [("刚才还在对面，突然成了同伴", "r"), ("队伍多了原来没有的技能", "b")]),
        ("给哥布林取过名字后，什么更有意思？", "PLAY",
         [("那只成了我能单独认得的伙伴", "o"), ("给不同魔物想不同称呼这件事", "i")]),
        ("在地图遇到一堆能沟通的魔物，最有满足感的是？", "PLAY ENG",
         [("能碰到想招的那一种", "c"), ("发现可以靠说话把遭遇收场", "o")]),
    ]),
    ("回想顿悟和数值", "前期提示，换名与成长不混。", [
        ("第一次看到顿悟，你最想重来哪一下？", "REVIEW PLAY",
         [("突然跳出提示时接住了操作", "f"), ("确认新技能以后真的能用", "g")]),
        ("你为什么会把一枚魔物勋章留很久？", "PLAY",
         [("给了队伍原本没有的一种能力", "b"), ("是探索时意外找到的那枚", "c")]),
        ("让一位同伴比刚进队更顺手，哪部分最有趣？", "STORE PLAY",
         [("慢慢换出合适的技能和勋章", "b"), ("越玩越记得她原来是什么样", "r")]),
    ]),
    ("回想城镇和美术", "早期自由交谈、宝箱及眼镜皆为基础。", [
        ("逛完一个游戏里的村镇，最容易记住什么？", "PLAY REVIEW",
         [("看起来多余的对话居然有提示", "p"), ("旅馆和商店留在画面里的样子", "a")]),
        ("给同伴换眼镜时，你最满意哪种结果？", "STORE PLAY",
         [("立绘多了我一直喜欢的小细节", "a"), ("做完后只看脸都知道是自己选的", "r")]),
        ("看到路外宝箱终于开了，你更高兴哪种事？", "PLAY REVIEW",
         [("以为只是远景，原来真能走到", "w"), ("箱子里的装备对现有配置有用", "b")]),
    ]),
    ("回想这一趟为什么玩下去", "开头、队伍或终局后可替换。", [
        ("最愿意给朋友讲起这趟冒险的哪一面？", "STORE PLAY",
         [("蓝发新人怎么遇到各族伙伴", "s"), ("普通魔物能跟在你身后这件事", "o")]),
        ("过结局后还有地图，你最想追回什么？", "PLAY",
         [("之前漏掉的隐藏区域是谁提到的", "p"), ("已经见过的魔物里哪个还能收来", "c")]),
        ("只玩到早期，你更记得哪种意外？", "STORE REVIEW",
         [("主角要边玩边领悟第一个技能", "g"), ("遭遇里还能和普通魔物说话", "o")]),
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
            'interpretation_boundary': "题目使用 Steam 本体中能独立体验的 JRPG 系统、地图、人物和剧情，不取成人情节、附加补丁和外部分发功能。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.hero-of-the-demon", "魔兽英雄", ["steam-1572330"],
    "Mousou Endemic 原作、OTAKU Plan 发行的 Hero of the Demon Steam 原生 Windows 正式本体，2021-08-13，简体中文，public 7164093。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("以正式中文 Steam 版的蓝发冒险者、普通魔物沟通、顿悟、魔物勋章、眼镜、宝箱和街镇探索为主。",
           "普通可招募魔物与剧情同伴的加入不混写。",
           "结局后的地图只给适用玩家，随题位保留早期经历。",),
)]
