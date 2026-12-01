"""十八辣 - 大话骰 Steam Windows 本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MOOMOODICE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "KUIHUA 官方 Steam 本体（香港商店）",
           "https://store.steampowered.com/app/2694720/Moo_Moo_Liars_Dice/?cc=hk&l=schinese",
           "Windows，2024-02-26 正式发布，简中繁中英文均支持。新手指导、多人吹牛和单挑、红黑单双色、系统语音、文字聊天、声音、不同厅房和骰盅外观。",
           "有区域限制，题设为成人玩家过往的可玩经历。"),
    source("API", "同 App 的香港 Steam 官方数据",
           "https://store.steampowered.com/api/appdetails?appids=2694720&cc=hk&l=schinese",
           "确认类型为 game、Windows、日期及发行商和实际简中标名。",
           "其他地区的商店状态不由香港证据推定。"),
    source("RULE", "版权方 SIBALA 系列官网：吹牛和红黑的界面词",
           "https://www.yippeekiyay.com.tw/",
           "该系列吹牛以数字、点数与开牌互动；红黑单双为游戏面板选项，交流和骰盅造型。声明虚拟道具不兑换现金。",
           "官网同时介绍移动版；只取已在 Steam 产品页面或 Steam 游戏画面出现的玩法。"),
    source("WOOD", "官方实机：木桌和金星",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2694720/ss_95b5171054f4b4808f341c1a7023cf19d9b2d755.1920x1080.jpg?t=1708939377",
           "桌面为暖色木纹、骰子、各自的头像和金色星星结算动画。",
           "仅引用同 Steam PC 本体截图中的按钮、外观或虚拟牌面。"),
    source("BLUE", "官方实机：蓝桌的骰盅伙伴",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2694720/ss_b2b3f98579570260859071db038ec73e99b9e8f5.1920x1080.jpg?t=1708939377",
           "蓝色圆桌、熊与雪人等造型、左上角聊天入口及左下音量图标。",
           "仅引用同 Steam PC 本体截图中的按钮、外观或虚拟牌面。"),
    source("CALL", "官方实机：吹牛界面和猫头骰盅",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2694720/ss_3911c6cacbb7143a3095c34c8b867be16bfc6a64.1920x1080.jpg?t=1708939377",
           "左侧明确标吹牛；下方数量、骰面、叫点，左上聊天，左下扬声器麦克风；猫、熊、圣诞老人、雪人外观和金星结算动画。",
           "仅引用同 Steam PC 本体截图中的按钮、外观或虚拟牌面。"),
]


GROUPS = [
    ("先认玩法", "观察从教程、熟悉玩法或房间人数开始。", [
        ("初进新手指导", "第一次进十八辣的新手指导，你先怎么做？",
         [("跟着指导把叫点按钮过一遍", "t"), ("先认桌上几个按钮，再按下一个", "navigation_information_review")], "STORE CALL"),
        ("单人对手还是多人", "看过吹牛大厅，有单挑也有多人房，你想进哪边？",
         [("去单挑房，专心跟一个人来回", "t"), ("去多人房，想看看桌上怎么聊", "o")], "STORE"),
        ("玩法名称对照", "看见「吹牛」和「红黑」，你想先看哪个？",
         [("进吹牛，先认叫点区域", "q"), ("去红黑看看它和吹牛的版面差在哪", "w")], "STORE RULE BLUE CALL"),
    ]),
    ("轮到你时", "只观察界面和选择，不评估报点是否有利。", [
        ("叫点两个格", "吹牛桌下方有数量和骰面，你习惯先调哪一格？",
         [("先把左边的数量选好", "navigation_information_review"), ("先把骰面那一格选好", "t")], "CALL"),
        ("听见上家叫点", "别家叫完点刚轮到你，你更想按哪个？",
         [("按叫点，把这个回合继续下去", "q"), ("点开牌，早点揭晓结果", "w")], "CALL STORE RULE"),
        ("第一桌吹牛", "看过叫点的演示，第一次自己操作你先干什么？",
         [("按界面填数量，看数字怎么出现在桌上", "t"), ("先看引用上一次叫点的提示框", "navigation_information_review")], "CALL STORE"),
    ]),
    ("骰盅想怎么用", "比较沿用熟悉外观、自己挑和欣赏别人的。", [
        ("猫和其他", "已有的骰盅里有猫造型，你这次怎么选？",
         [("换上猫，看看摆在桌上的样子", "a"), ("用原来的，好在桌上认出自己", "h")], "STORE CALL"),
        ("蓝桌伙伴", "回到蓝桌看到熊和雪人，你会先留意什么？",
         [("看哪一个造型最适合这桌颜色", "a"), ("先认清这两个骰盅分别在哪个座位", "navigation_information_review")], "BLUE"),
        ("第一回改外观", "第一次能换已经有的骰盅，你先做什么？",
         [("翻一翻选项，挑自己喜欢的造型", "a"), ("今天不动外观，先按熟悉的模式", "t")], "STORE BLUE CALL"),
    ]),
    ("安静还是开聊", "比较交流形式和自己看屏幕的节奏。", [
        ("开打前说句话", "和朋友在一张吹牛桌开始前，你怎么打招呼？",
         [("打字说一句", "o"), ("在语音里说一声", "r")], "STORE CALL"),
        ("左上气泡按钮", "桌上有人发消息时，你会怎么读？",
         [("打开聊天看他们在说什么", "o"), ("先看自己这轮轮到没轮到", "q")], "STORE CALL"),
        ("麦克风图标", "你只想安静玩一局，看到座位旁麦克风，你怎么选？",
         [("先关麦，专心看桌上的叫点", "pace_flexible"), ("留着听别人说，自己用文字回", "o")], "STORE CALL BLUE"),
    ]),
    ("星星动画以后", "区分视觉、看本局结果和向下一局。", [
        ("结算大标题", "吹牛亮出金色结算牌，你第一眼看哪处？",
         [("看中间显示的最后叫点", "management_status_review"), ("看几个骰盅伴着星星的画面", "a")], "CALL"),
        ("木纹的星星", "木纹桌亮起星星那一刻，你下一步会？",
         [("多停一会儿看演出收尾", "a"), ("收心，等下一局的提示", "q")], "WOOD STORE"),
        ("合桌结束", "一桌吹牛过完，要打下一桌你会怎么选？",
         [("留在熟人的房里把话聊完", "o"), ("去单挑房换种节奏", "t")], "STORE CALL"),
    ]),
    ("回合怎么跟住", "比较内置提示、轮次和画面。", [
        ("刚上桌找自己", "第一次入吹牛桌，你先认哪里的信息？",
         [("先认底下自己的骰子和按钮", "navigation_information_review"), ("看看一圈座位和昵称，知道在跟谁玩", "o")], "CALL"),
        ("人数转一圈", "多人桌上名字绕了一圈，你怎么跟住当前一轮？",
         [("先看最后叫点的文字提示", "navigation_information_review"), ("看座位变化，留意下一个是谁", "o")], "CALL STORE"),
        ("开牌看结果", "这一轮开牌后，你接下来想做什么？",
         [("看看最后的点数是怎么写出来的", "management_status_review"), ("换张桌试试其他人怎么报", "o")], "CALL RULE STORE"),
    ]),
    ("选房按什么", "比较聚会、少人练习和界面细节。", [
        ("换去另一桌", "想换吹牛厅房，你先关心什么？",
         [("看有没有熟人想再聊一局", "o"), ("找自己还没玩过的房间形式", "w")], "STORE"),
        ("单挑熟悉键", "刚进单挑，轮到你前，你会先做什么？",
         [("先认桌上的按钮，再继续", "t"), ("先和对面打个招呼", "o")], "STORE CALL"),
        ("不同语言玩家", "同桌有人用你没看懂的文字，你会怎么接？",
         [("发一条短短的问候再玩", "o"), ("这局主要跟界面上的叫点走", "navigation_information_review")], "STORE CALL"),
    ]),
    ("还剩一局时间", "比较继续熟悉、试新模式和收尾。", [
        ("今天就一桌", "今晚只够玩一桌，你怎么选？",
         [("玩一把已经最熟的吹牛", "t"), ("去看看不同于吹牛的红黑界面", "w")], "STORE RULE BLUE CALL"),
        ("蓝桌灯光", "开进蓝桌，空当里你先聊什么？",
         [("同桌骰盅造型选得真有意思", "a"), ("先问对方想不想多玩一回", "o")], "STORE BLUE"),
        ("从叫点到确认", "吹牛第一次能完整操作后，你接下来做什么？",
         [("再走一遍流程，把按钮记熟", "t"), ("换到熟人同桌，边聊边玩", "o")], "STORE CALL"),
    ]),
    ("记得一桌的方式", "区分人物、界面和气氛。", [
        ("猫在桌中央", "玩过猫骰盅那桌，回想最先出现的是什么？",
         [("猫靠在骰子上的画面", "a"), ("这些人手里的骰盅一眼就分得开", "o")], "CALL"),
        ("蓝桌一圈", "回想蓝桌上有雪人、熊那局，什么最让你记住它？",
         [("蓝色桌面上站着一圈小玩偶", "a"), ("名字和座位排得很显眼", "navigation_information_review")], "BLUE"),
        ("木桌先看", "说到木纹那桌，你还记得哪个细节？",
         [("星星把整张桌照亮的感觉", "a"), ("头像周围那一整圈骰子", "w")], "WOOD"),
    ]),
    ("社交让人记住", "观察文字、声效与参与人数如何影响体验。", [
        ("和朋友一桌", "回想同熟人玩吹牛，什么最容易想起来？",
         [("对方在语音里面的反应", "o"), ("自己一点点把叫点流程弄清的过程", "t")], "STORE CALL"),
        ("安静关麦一局", "用过吹牛桌语音，什么让你更容易沉进去？",
         [("听着桌上的人来回说话", "o"), ("声音关小后，能留意桌面那些动效", "a")], "CALL STORE"),
        ("单人一对一", "回想单挑房，哪一点更合你胃口？",
         [("和一个对手来回，节奏好跟", "t"), ("只要聊一个人，也能把一局变得有意思", "o")], "STORE RULE"),
    ]),
    ("规则回想", "观察对流程、揭示和内容更新的兴趣。", [
        ("第一次理解叫点", "第一次明白吹牛的叫点格式，你最记得什么？",
         [("数量和点数分别占一个格", "navigation_information_review"), ("第一次靠自己把一轮做完整", "t")], "CALL STORE RULE"),
        ("红黑和吹牛", "已经玩过红黑和吹牛，你会如何记住两者？",
         [("桌面颜色和提示符号的区别", "a"), ("每局我到底在做哪种选择", "p")], "BLUE CALL STORE RULE"),
        ("翻出来那一回", "回想吹牛开牌时，最让你喜欢的是哪点？",
         [("等一会儿终于看到结局", "s"), ("看到桌上不同人的反应", "o")], "STORE CALL RULE"),
    ]),
    ("为什么重开旧局", "比较设计、朋友和继续摸规则。", [
        ("重回熟悉骰桌", "下一次重开，哪一点更容易让你想到十八辣？",
         [("换一个以前没认真看过的骰盅", "a"), ("想再和原来那桌人聊几句", "o")], "STORE BLUE CALL"),
        ("新手回来", "回想刚从新手指导出来那阵，哪一点愿意再体验？",
         [("能按自己的速度把按键熟一遍", "t"), ("看看不同房间里是什么气氛", "o")], "STORE"),
        ("一对一或多人", "两种人数都体验过，什么更能让你再开一局？",
         [("想找人聊几句，和多人玩", "o"), ("就想安静跟着一对一的流程", "pace_flexible")], "STORE CALL"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MOOMOODICES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MOOMOODICE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里只记录你在虚拟骰桌上对规则提示、界面造型、互动和节奏的个人取舍。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="moomooliarsdicesteam", title="十八辣 - 大话骰", game_ids=["steam-2694720"],
    scope="KUIHUA HONG KONG CO LIMITED 2024年2月26日向特定市场公开发行的 Steam Windows 本体。题设按已玩过的窗口、吹牛和单挑房、骰盅与聊天体验。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简体官方名十八辣 - 大话骰，繁体十八辣 - 大話骰，官网系列简称十八辣；Steam 英文商店名 Moo Moo Liar's Dice。",
        "运营方将此作标为18+，该套题面为回顾已玩体验。Steam 香港区证实本体公开，其他地区入库和当前匹配状态未验证；不按当前区服功能启动测试。",
        "不要求金币、道具购买与付费皮肤，只用按键、社交、骰盅画面与固定游戏规则。另有移动版，排除移动端独有模式。",
    ],
    modes=[dict(id='default', label="十八辣 - 大话骰 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
