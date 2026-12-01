"""喵喵幸存者 Steam 3029910 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("FELINESURVIVOR455_" + key, name, url, 'official_product', note,
                 "一拳工作室 Feline Survivor Steam Windows 正式本体（2025 年 8 月 23 日）正式简中名《喵喵幸存者》，英文 Feline Survivor，繁体用字可搜《喵喵倖存者》（商店繁中页面仍显示简体产品名）。题目针对付费 Windows App 3029910，分开处理 Steam Demo 3029970 与其他名字类似的猫咪幸存者游戏。商店金币和掷骰均为局内虚拟资源，无现金或其他玩法；不预设每张棋盘的固定圈数。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("STORE", "Steam 开发者商店｜喵喵幸存者",
            "https://store.steampowered.com/app/3029910/Feline_Survivor/?l=schinese",
            "正式双语名、巫喵乐乐、掷骰、叠格、相邻联动、道具与星球。"),
    _source("LAUNCH", "一拳工作室 Steam 公告｜The game is LIVE!",
            "https://steamcommunity.com/games/3029910/announcements/detail/529855657693675797",
            "开发者宣布正式付费版本开放，锁定本体而非试玩。"),
    _source("DESERT", "开发者实机图｜沙地棋盘",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_2f1d25e2d8e931bed9017e2ef6db33b7eaedb897.1920x1080.jpg?t=1755934543",
            "骰子、不同颜色宝石、商店界面、物品槽和一列属性。"),
    _source("GREEN", "开发者实机图｜绿地棋盘",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_b4e4f807cccafc9b115cc90d2a3a5ff0e58aaea7.1920x1080.jpg?t=1755934543",
            "成排红宝石、增益格、手边物品、商店六格和投掷按钮。"),
    _source("MEADOW", "开发者实机图｜绿地实时关",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_7f9bfd47ab5f4ababd0e1c299596f66a938d2812.1920x1080.jpg?t=1755934543",
            "喵喵角色、时间倒数、金币与三格物品。"),
    _source("BLUE", "开发者实机图｜蓝色实时关",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_53cc65e07fed6a9cf8fdf84053d004ed50b390fa.1920x1080.jpg?t=1755934543",
            "蓝地道具快捷栏、三枚消耗品和即时掉落。"),
    _source("GUARDIAN", "开发者实机图｜雪地守护者",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_2d347056dcebb25c4e0fdcf081aadda2f65d5d99.1920x1080.jpg?t=1755934543",
            "喵喵、蓝色星状技能、关底血条和物品槽。"),
    _source("BOSS", "开发者实机图｜黄地关底",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3029910/ss_a2121814fbef7dae36d4527470ebbaa1c1ab6e62.1920x1080.jpg?t=1755934543",
            "不同喵喵角色，关底时间、血条和金币。"),
    _source("PLAY", "Steam 简中本体首发评测｜浮生评测等玩家",
            "https://steamcommunity.com/app/3029910/reviews/?browsefilter=toprated&filterLanguage=schinese",
            "实际两阶段、泥土和金属判定、宝石三联、道具邻近、商店可刷新、一圈过半与最后一轮的守护者及各星球差异。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["FELINESURVIVOR455_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': "正式简中名《喵喵幸存者》，英文 Feline Survivor，繁体用字可搜《喵喵倖存者》（商店繁中页面仍显示简体产品名）。题目针对付费 Windows App 3029910，分开处理 Steam Demo 3029970 与其他名字类似的猫咪幸存者游戏。商店金币和掷骰均为局内虚拟资源，无现金或其他玩法；不预设每张棋盘的固定圈数。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "felinesurvivor455", "喵喵幸存者", ["steam-3029910"],
    "一拳工作室 Feline Survivor Steam Windows 正式本体（2025 年 8 月 23 日）",
    [
        _slot(1, "还没投骰子，先给棋盘留什么", [
            ("opening_soil_metal",
             "棋盘上剩下一些能布置的格子。你想先补泥土格，还是金属格？", "STORE PLAY DESERT",
             [("补泥土格，多留几个进实时关的机会", "c"), ("补金属格，多留几处给喵喵加成", "y")]),
            ("first_adjacent_red",
             "绿地棋盘上已经并排放了两块红宝石。新的一块摆在哪儿？", "GREEN PLAY STORE",
             [("挨着这两块，凑出连在一起的三格", "y"), ("放到喵喵眼前，这几步就有机会踩", "f")]),
            ("new_cat_build",
             "新一局换了只喵喵，棋盘开局还能自由搭。你先做什么？", "STORE LAUNCH GREEN BOSS",
             [("照上次顺手的布局先铺一圈", "y"), ("用这只喵喵试一套不同的组合", "i")]),
        ]),
        _slot(2, "格子升级和留空间的真实取舍", [
            ("repeat_steel_stack",
             "又拿到一块同样的金属增益。你会叠上去，还是先铺一格？", "STORE DESERT PLAY",
             [("叠起来，把那个效果升一级", "g"), ("摆到旁边，多一格能踩到", "y")]),
            ("soil_gem_color",
             "泥土格上已经有几块黄宝石，商店又出了另一种颜色。你想怎么花？", "PLAY DESERT",
             [("凑黄宝石，争取拉长已有的连线", "y"), ("买新颜色，试试能点亮什么词条", "i")]),
            ("upgrade_attached_modifier",
             "新道具格只加成附近的技能。放上棋盘时，你想挨着谁？", "PLAY GREEN",
             [("挨着我这局用得顺手的技能格", "g"), ("挨着新技能格，看看组合会怎样", "i")]),
        ]),
        _slot(3, "看棋盘进度还是看当前属性", [
            ("before_throw_dice",
             "还没按「投骰」，你会先看棋盘，还是看左边的属性？", "DESERT GREEN",
             [("看棋盘，想想掷到几点会落在哪些格", "p"), ("看属性，找这只喵喵最缺的一项", "g")]),
            ("patch_next_area",
             "已经快转完一圈，可骰子还没踩到升过级的属性格。你会怎么调？", "STORE PLAY GREEN",
             [("先留着这块，等下一圈还有机会", "y"), ("先去补别的属性，别一直等它", "b")]),
            ("speed_luck_boost",
             "商店出了速度和幸运两种属性格，金币只够一个。你挑哪块？", "STORE DESERT",
             [("选速度，想让实时关走得顺点", "f"), ("选幸运，试试这项堆高以后的样子", "i")]),
        ]),
        _slot(4, "商店里预算只能先做一件事", [
            ("shop_refresh_or_buy",
             "商店有一块用得上的宝石，但没有你想找的技能格。你会怎么买？", "GREEN PLAY",
             [("先买能接上棋盘的宝石", "c"), ("用局内金币刷新，继续找技能格", "b")]),
            ("coin_potion_or_tile",
             "手边金币够在这轮买一件东西。你会优先拿什么？", "STORE DESERT PLAY",
             [("买个补血瓶，手头有件应急的东西", "h"), ("留给能一直摆在棋盘上的地块", "y")]),
            ("shop_gap_no_buy",
             "商店这批格子都接不出你想要的效果。下一步怎么选？", "GREEN PLAY",
             [("先存下金币，按原布局再走几步", "y"), ("买个用途不同的格子，临时换个想法", "i")]),
        ]),
        _slot(5, "在实时关决定怎样花局内道具", [
            ("clock_consume_vs_save",
             "蓝色实时关里，物品栏还有能停时间的钟。你什么时候用？", "STORE BLUE",
             [("现在就用，缓一缓这轮压力", "f"), ("先收着，等下一场更难时用", "y")]),
            ("health_potion_pick_when",
             "实时关里还能补血，离倒计时结束也不远了。你怎么选？", "STORE MEADOW",
             [("现在喝，接下来跑得稳一点", "h"), ("留着药瓶，试试把这轮撑完", "t")]),
            ("flash_item_last_run",
             "快到一圈末尾，手里还有瞬移道具。你会在哪时用它？", "STORE PLAY BLUE",
             [("这场就用，看看当前走位能不能更顺", "f"), ("留到回起点的那场额外挑战", "y")]),
        ]),
        _slot(6, "当增长没跟上时调整下一圈", [
            ("mini_guardian_hold",
             "小关底那场可以撑到倒计时结束。你这局更想试什么？", "MEADOW PLAY",
             [("尽量稳住，把这一圈走完", "h"), ("争取多拿小关底给的特殊被动", "t")]),
            ("after_coin_pickup",
             "在蓝地实时关捡到一笔钱。回棋盘第一件事做什么？", "BLUE GREEN PLAY",
             [("给棋盘上已经连起来的格子升级", "g"), ("补下一轮最想遇到的格子", "y")]),
            ("skill_gem_inactive",
             "拿到新技能格，词条要的宝石还不够。你会怎么处理？", "PLAY GREEN",
             [("先用它，后面再慢慢凑宝石", "i"), ("先留位置给现在就能发挥的格子", "y")]),
        ]),
        _slot(7, "选择装备搭法与路线习惯", [
            ("guard_star_new_cat",
             "换了只新喵喵，面前有守护星和结界两种搭法。你想先试哪个？", "STORE GUARDIAN",
             [("守护星，看看绕着角色是什么感觉", "a"), ("结界，先试试贴近角色时的效果", "b")]),
            ("new_planet_style",
             "从绿地换到另一颗星球，画面和怪物都变了。你会怎么开局？", "STORE MEADOW BLUE PLAY",
             [("保留熟悉的配装，先看新星球的变化", "w"), ("顺势换一套配装，看看有没有新玩法", "i")]),
            ("floor_bonus_first",
             "棋盘上已经铺了几块角色增益。下一次想加防御，还是补闪避？", "STORE GREEN",
             [("优先防御，让这一轮那些失误代价小些", "y"), ("优先闪避，试试角色变灵活的效果", "f")]),
        ]),
        _slot(8, "离这轮结束不远时选下一步", [
            ("board_loop_one_left",
             "眼看要绕回起点了，金币还能调一处。你会改哪里？", "PLAY GREEN",
             [("补一处没连上的金属格", "y"), ("把常踩的技能格再升一级", "g")]),
            ("dice_one_after_plan",
             "骰子停在1点，离原来想踩的格子还差几步。你怎么想下一轮？", "STORE GREEN",
             [("继续养原来的那格，等下一次机会", "t"), ("把这几步也留给有用的效果", "y")]),
            ("checkpoint_next_build",
             "刚在关底试出一套顺手的搭法。下一局，你准备保留什么？", "GUARDIAN BOSS STORE",
             [("保留那套格子，用另一只喵喵", "i"), ("保留原来的喵喵，试新布局", "b")]),
        ]),
        _slot(9, "回想连格成功与随机落格", [
            ("reflect_gem_chain",
             "红宝石排成一串之后，哪个瞬间更让你高兴？", "GREEN PLAY",
             [("第一段宝石终于连了起来", "y"), ("新连锁把以前没亮的词条点亮了", "b")]),
            ("reflect_land_on_good_tile",
             "骰子真的停到你花金币升过的那格。你更喜欢哪一点？", "DESERT STORE",
             [("等了几圈，终于踩到期待的位置", "t"), ("看到这道格子效果马上起作用", "f")]),
            ("reflect_third_tile_find",
             "有一块宝石刚好接上原来的两块。你更记得什么？", "PLAY GREEN",
             [("商店恰好刷出它的那刻", "c"), ("自己早先留好位置，现在刚好接上", "y")]),
        ]),
        _slot(10, "回想角色与两个阶段", [
            ("reflect_lele_one",
             "巫喵乐乐总掷1点，还特意做了个棋盘世界。你更记住哪一头？", "STORE LAUNCH",
             [("倒霉的乐乐把规则改过来这件事", "r"), ("棋盘让小点数也能发挥作用的感觉", "p")]),
            ("reflect_switch_phase",
             "从棋盘跳进实时关时，你更爱等哪个结果？", "STORE DESERT MEADOW",
             [("落到哪一格，能不能拿到想要的加成", "y"), ("刚配好的喵喵在实时关跑起来是什么样", "f")]),
            ("reflect_choose_cat_why",
             "挑喵喵时，最后更常决定你选谁的是哪点？", "STORE BOSS GUARDIAN",
             [("这只喵喵的造型对我的胃口", "a"), ("它能配出我正想试的组合", "b")]),
        ]),
        _slot(11, "回想一轮玩完后的成就感", [
            ("reflect_finish_guardian",
             "碰到星球关底时，你更喜欢怎样回想过关？", "GUARDIAN BOSS PLAY",
             [("前面几圈的布置这回终于派上用场", "y"), ("临场有点乱，还是自己扛到了最后", "t")]),
            ("reflect_consumables_saved",
             "回想物品栏的钟表和药瓶，你更满意哪类用法？", "STORE BLUE",
             [("留到最合适的那一次再用", "y"), ("早一点用掉，趁顺手多捡一轮金币", "c")]),
            ("reflect_map_economy",
             "通关后回看棋盘，你最想和人说哪件事？", "PLAY DESERT GREEN",
             [("这局是怎么把金币省下来买格子的", "y"), ("那个本来没指望的格子后来意外好用", "i")]),
        ]),
        _slot(12, "记住的地方决定下一局", [
            ("reflect_new_planet",
             "回想不同星球，你最想再玩哪一种？", "STORE MEADOW BLUE GUARDIAN",
             [("还没认全地图和小怪的那颗", "w"), ("有自己铺得最顺的一圈的那颗", "y")]),
            ("reflect_game_board_not_time",
             "再开一局时，你最想验证哪件事？", "STORE PLAY GREEN",
             [("同色宝石换一种排法，还能不能连上", "p"), ("不到最后关头就换掉原来的配装会怎样", "i")]),
            ("reflect_simple_tradeoff",
             "回想手边金币不多的那轮，你最喜欢的成果是什么？", "PLAY STORE DESERT",
             [("守住预算，还是把要用的格子慢慢买齐", "y"), ("靠新掉落的一件道具撑过了当时那场", "f")]),
        ]),
    ],
    SOURCES,
)]
