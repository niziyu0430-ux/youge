"""庄家末日 Steam 4521270 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("DEALERSDOOM488_" + key, name, url, 'official_product', note,
                 "HanchengMiao 2026 年 4 月发行的《庄家末日》（Dealer's Doom）Steam 4521270 Windows/macOS 单机正式本体，使用官方简中名称。牌桌为虚构闯关，金币和筹码属游戏内资源。题目只问游戏内的楼层、特殊能力、单机结算和收藏偏好。描述能力以同一局实际可选为条件。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "HanchengMiao Steam 简体中文本体页",
            "https://store.steampowered.com/app/4521270/Dealers_Doom/?l=schinese",
            "10 层、38 种能力、9 个起始契约、7 种服务；规则变化、虚构筹码、局外金币、图鉴与成就。"),
    _source("features", "HanchengMiao Steam 本体无障碍和版本",
            "https://store.steampowered.com/app/4521270/Dealers_Doom/",
            "单人、随时保存、自定步调、文字大小和音量、键盘和鼠标可单独操控。"),
    _source("ach", "Steam 本体成就",
            "https://steamcommunity.com/achievements/4521270?l=schinese",
            "Fresh Deal 首次过第一层、第五层成就、完整通关、Phoenix Down、全图鉴和 Boss Rush。"),
    _source("main", "开发者实机截图：主菜单",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4521270/abfc2361bd78ab074608f7ceffd0c504e3ff387d/ss_abfc2361bd78ab074608f7ceffd0c504e3ff387d.1920x1080.jpg?t=1775100285",
            "New Run、Continue、Vault、Settings、Codex、How To Play 和地窖中的牌桌背景。"),
    _source("bar", "开发者实机截图：酒吧服务站",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4521270/f1150a30a6b9889221ac0000389e82957c2c9691/ss_f1150a30a6b9889221ac0000389e82957c2c9691.1920x1080.jpg?t=1775100285",
            "三项只作用于下一轮的饮品效果，明确可选一项或 Skip 直达能力选择，右栏说明。"),
    _source("table", "开发者实机截图：楼层与规则栏",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4521270/057afe1499e1a141e0d3e35a2e314f97acd662b6/ss_057afe1499e1a141e0d3e35a2e314f97acd662b6.1920x1080.jpg?t=1775100285",
            "左边本层新规、此前生效规则和核心规则，右边现有能力，下方楼层和进度。"),
    _source("codex", "开发者实机截图：图鉴",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4521270/04b321e756eac5489207d35a8ec68d9c8ec4cd82/ss_04b321e756eac5489207d35a8ec68d9c8ec4cd82.1920x1080.jpg?t=1775100285",
            "开局契约和通关能力的区分；能力、Boss、饮品及 Boss 能力四页、进度与锁定条目。"),
    _source("ability", "开发者实机截图：楼层奖励",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4521270/98696d82b66103fd5ee35ce3699b237134740c97/ss_98696d82b66103fd5ee35ce3699b237134740c97.1920x1080.jpg?t=1775100285",
            "通关后的一项能力奖励；多个位置可择，有分牌和两种不同连胜能力。"),
    _source("trailer", "开发者实机预告",
            "https://video.akamai.steamstatic.com/store_trailers/4521270/1232091351/a5150c39a637002d0277c70c55e6a247f0b65814/1773563319/hls_264_master.m3u8?t=1773836855",
            "实机可见重抽弹窗、分别列出的两手结算、存档提示、可用服务、能力选择和新局选择契约。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["DEALERSDOOM488_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': "题目只问游戏内的楼层、特殊能力、单机结算和收藏偏好。描述能力以同一局实际可选为条件。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "dealersdoom488", "庄家末日", ["steam-4521270"],
    "HanchengMiao 2026 年 4 月发行的《庄家末日》（Dealer's Doom）Steam 4521270 Windows/macOS 单机正式本体，使用官方简中名称。牌桌为虚构闯关，金币和筹码属游戏内资源。",
    [
        _slot(1, "开局之前决定先准备什么", [
            ("choose-starting-contract",
             "解锁了新契约，下一局你会带哪张？", "store trailer",
             [("试刚解锁的，看看这局会变成什么样", "i"), ("带上用惯的，给自己一个熟悉的开局", "p")]),
            ("between-run-menu",
             "回到地窖主菜单，你先开金库还是进新局？", "main store",
             [("进金库看新解锁了什么", "g"), ("直接开局，把刚想到的打法试一遍", "q")]),
            ("how-to-play",
             "刚打开《庄家末日》，你先看教程还是先开一局？", "main",
             [("从「怎么玩」看懂这个游戏怎样过层", "y"), ("先自己打到一两层，边玩边认牌桌", "w")]),
        ]),
        _slot(2, "规则变动时决定行动前先看哪边", [
            ("new-rule-panel",
             "刚到新一层，你会先读本层新规还是直接发牌？", "table",
             [("先把左边新增的那条看清楚", "y"), ("先打一手，实际感受这层有什么变化", "i")]),
            ("earlier-active-rules",
             "牌桌行为和预想不同，你先查旧规则还是能力？", "table",
             [("翻左边还生效的前层规则", "y"), ("对照右边已选的能力", "b")]),
            ("disabled-option",
             "新楼层把常用按钮禁了，你会怎么适应？", "store table",
             [("读一下这层为什么禁用它", "y"), ("先用还亮着的操作试一轮", "p")]),
        ]),
        _slot(3, "在服务站决定要不要动用一次性选项", [
            ("skip-the-bar",
             "酒吧服务站只剩一次选择，你会选效果还是跳过？", "bar",
             [("挑一个只管下一轮的效果", "i"), ("跳过酒吧，直接去选能力", "b")]),
            ("peek-the-next-floor",
             "服务站刷出侦察楼层，你更想怎么走？", "trailer",
             [("先选侦察，提前看看下一层的变化", "y"), ("先不侦察，到了下一层再看", "w")]),
            ("pass-or-one-off",
             "看到服务站给重抽通行证，你会拿还是留着筹码？", "trailer store",
             [("拿通行证，试试这局的重抽玩法", "i"), ("把虚拟筹码带去下一层", "b")]),
        ]),
        _slot(4, "把奖励分给当前路线或留出新路线", [
            ("ability-fork",
             "奖励同时有分牌能力和连胜能力，你选哪类？", "ability",
             [("分牌，想试一条新构筑", "i"), ("连胜，继续加强目前在玩的路线", "b")]),
            ("three-counts-as-ace",
             "刷到能把 3 当 A 的能力，你想选它吗？", "codex store",
             [("选，想看看规则被改写后的样子", "i"), ("留给已经在用的能力类型", "b")]),
            ("protect-or-preview",
             "过层时能选失败保护或预览下一张，你挑哪个？", "store",
             [("选失败保护，让这一局多一点余地", "b"), ("选预览，想看游戏会给我什么信息", "y")]),
        ]),
        _slot(5, "在桌面弹窗和结算间选择行动顺序", [
            ("redraw-dialog",
             "按出重抽弹窗，已经发的那张牌你留还是换？", "trailer",
             [("留下这张，看看这回合怎么收尾", "p"), ("用掉这次重抽，试试它怎样改变牌面", "i")]),
            ("two-hand-results",
             "分牌后的两手分别结算，你先看明细还是开下一轮？", "trailer",
             [("对比两手的结算栏", "y"), ("继续，保留这一局的节奏", "q")]),
            ("current-progress",
             "进度条快够过层了，你先看进度还是看能力栏？", "table store",
             [("看还差多少过层", "q"), ("翻能力栏，看看这层已经用了什么", "b")]),
        ]),
        _slot(6, "从一次失败或暂停恢复游玩", [
            ("after-run-coin",
             "失败结算拿到游戏金币，你先查契约还是服务？", "store main",
             [("看能不能解锁新的开局契约", "b"), ("看服务站会不会多一个选项", "w")]),
            ("end-of-session",
             "刚过一层但该休息了，你会存档还是再打一轮？", "features trailer",
             [("存下这一局，下次接着来", "h"), ("再打一轮，看看新规则实际怎样", "w")]),
            ("resume-pause",
             "点继续回到上次的楼层，你先找规则还是翻能力？", "main table features",
             [("读这一层的特殊规则，接回上下文", "y"), ("先看上次选了哪些能力", "b")]),
        ]),
        _slot(7, "用图鉴解决不同问题", [
            ("codex-two-tabs",
             "图鉴里的能力和 Boss 两页，你先翻哪页？", "codex",
             [("能力页，看看忘了哪条说明", "b"), ("Boss 页，想起下一层有哪些变化", "q")]),
            ("hidden-entry",
             "图鉴还有灰着的能力，你下局想留意它们吗？", "codex store",
             [("想，碰到没见过的就试一下", "c"), ("照自己的路线选，回头再补图鉴", "b")]),
            ("codex-service-and-power",
             "刚从服务站回来，你更想翻饮品页还是 Boss 能力页？", "codex bar",
             [("饮品页，看看还有哪些桌面效果", "w"), ("Boss 能力页，下个楼层可能用得上", "y")]),
        ]),
        _slot(8, "按自己的目标决定要不要挑战下一步", [
            ("after-first-floor",
             "首次通关第一层后，你想马上继续还是先看看成就？", "ach store",
             [("马上去下一层体验新规则", "q"), ("先记下 Fresh Deal 的解锁", "c")]),
            ("vault-or-achievement",
             "完成一轮后，你先核成就还是去金库？", "ach main store",
             [("去成就页看看这次点亮了什么", "c"), ("去金库看下局能增加什么", "g")]),
            ("text-size-option",
             "规则栏的字看久了费劲，你会调字号还是先打一轮？", "features table",
             [("把字调大，下一层也能看清", "h"), ("先打完这一轮，再回来改设置", "q")]),
        ]),
        _slot(9, "回想最能体现规则被改写的一刻", [
            ("changed-floor-memory",
             "想起第一次遇到楼层禁用动作，你最记得什么？", "store table",
             [("常用的按钮突然不能点了", "f"), ("自己用剩下的操作重新摸清牌桌", "p")]),
            ("ability-illusion-memory",
             "回想能把 3 当 A 的能力，你为什么记得它？", "codex",
             [("一张熟悉的牌突然有了新用法", "i"), ("它和已有能力能拼在一起", "b")]),
            ("scout-memory",
             "想起头回在服务站选侦察，你更期待什么？", "trailer",
             [("提前知道楼层怎样变，心里有数", "y"), ("终于看见之前没遇到的楼层", "w")]),
        ]),
        _slot(10, "回想这局最愿记住的构筑或恢复过程", [
            ("phoenix-memory",
             "遇到凤凰复生那回，你最记得什么？", "ach store",
             [("以为结束时游戏又给了一轮", "f"), ("这一路选到的能力终于接上了", "b")]),
            ("streak-memory",
             "连胜构筑跑起来那局，哪一点最好玩？", "ability store",
             [("看前面选的几项奖励一起生效", "b"), ("看楼层进度一段一段往前跳", "q")]),
            ("loss-currency-memory",
             "输了还能开金库，对你吸引力最大的是哪部分？", "store main",
             [("这一局的游戏金币没有白攒", "g"), ("下次能带一张不一样的契约", "w")]),
        ]),
        _slot(11, "回想收藏与通关何时给人成就感", [
            ("fifth-memory",
             "第一次过第五层，你更想记下什么？", "ach store",
             [("过了这个明显的阶段目标", "q"), ("一路试出来的这套能力组合", "b")]),
            ("all-boss-memory",
             "看见 Boss Rush 成就后，什么最让你满意？", "ach store",
             [("终于把一层层头目全见过了", "c"), ("遇到规则变化时我越来越能适应", "p")]),
            ("ability-entry-memory",
             "点亮一条图鉴时，你更在意新内容还是总进度？", "codex",
             [("想读刚出现的完整能力说明", "w"), ("看 38 格的能力总进度往前走", "c")]),
        ]),
        _slot(12, "回看《庄家末日》最有辨识度的画面", [
            ("cellar-memory",
             "想起主菜单的地窖，最先浮现在脑中的是？", "main",
             [("火把照着的绿绒牌桌", "a"), ("每次从这里开新局的期待", "q")]),
            ("bar-memory",
             "想起酒吧服务站，你记的是三项菜单还是跳过按钮？", "bar",
             [("每次刷出哪三种桌面效果", "w"), ("随时跳过，按我本来的构筑走", "b")]),
            ("last-recap",
             "通关一整局后，你最想再看的是哪一段？", "ach trailer",
             [("看看过层时每次选了什么能力", "b"), ("想起哪一层第一次让我换思路", "p")]),
        ]),
    ],
    SOURCES,
)]
