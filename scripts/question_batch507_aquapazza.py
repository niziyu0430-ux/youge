"""AQUAPAZZA 梦幻对决 Steam Windows 正式版独立问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AQPAZ_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "PC 正式商店与中文书名",
           "https://store.steampowered.com/app/3229260/AQUAPAZZA_Aquaplus_Dream_Match/?l=schinese",
           "AQUAPLUS 开发，DMM GAMES 与 Shiravune 发行。Steam Windows。本作有来自传颂之物、ToHeart2、白色相簿等系列的 13 位出战和 13 位搭档。",
           "商店中文标题与游戏语言支持分列，Steam 语言表只把中文界面/字幕列作繁中。"),
    source("EMOTE", "Steam 英文商店情绪系统与 Splash Arts",
           "https://store.steampowered.com/app/3229260/AQUAPAZZA_Aquaplus_Dream_Match/",
           "PC 本体有角色好感度变化与 Splash Arts 画面、两种操作、伙伴援护。",
           "只问游戏读法和画面印象，不提供招式指令和操作序列。"),
    source("STORY", "EXNOA 公开的 PC 专属故事和系统介绍",
           "https://prtimes.jp/main/html/rd/p/000005153.000032953.html",
           "常规剧情追查幕后人物。另一套小故事展现各角色自己的情节。可在常规操作和简单操作之间选择，选择一位主角和单独一位搭档。",
           "小故事以已经可选为条件，避免跨版本援引全部具体解锁条件。"),
    source("CAST", "EXNOA 的 PC 正式角色与声优简介",
           "https://prtimes.jp/main/html/rd/p/000005153.000032953.html",
           "正式名单中 Multi 和哈克奥罗、卡露拉等可主控；森川由绮和绪方理奈为白色相簿的搭档；其他实际角色见 Steam 实机画面。",
           "只使用发行方确认的分类、人物和世界观。"),
    source("HUD", "AQUAPLUS 开发方画面说明",
           "https://aquaplus.jp/aquapazza/system.html",
           "主角像随好感度改变脸色和外环，另有单独搭档头像与下方数条；三项在 PC 官网及 PC 图中可旁证。",
           "旧版同图标只旁证双头像/表情环用途，不继承街机的操作、限制和线上。"),
    source("PATCH", "Steam 2026-02-09 的 PC 更新",
           "https://steamcommunity.com/games/3229260/announcements/detail/534374481398858287",
           "PC 更新明确 Steam 离线模式下可离线启动，改善键盘模式与部分界面。",
           "不把后续联网改善当作既有，题目均不要求匹配或网战。"),
    source("MODES", "Steam Windows 正式版本的实际试玩评测",
           "https://store.steampowered.com/app/3229260/AQUAPAZZA_Aquaplus_Dream_Match/#app_reviews_hash",
           "Nyanco Channel 实际试玩列明训练、分数挑战、对战、画廊。Reinaldo Skylab 等玩家同时确认训练。",
           "分数取自本地实际体验；不套 PS3 的具体画廊解锁和设置。", "firsthand"),
    source("EXPO", "PC 官方实机，Comic Party 展会",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3229260/ss_6b1185b68bf4a68aa3d6d54c79c921fd1d3c17df.1920x1080.jpg?t=1782997867",
           "Rhiannon、柏木千鹤主头像和两边小头像均出现，背景有 COMIC PARTY 标牌、摊位和展客。",
           "只使用镜头和明确人物，不断言每个模式都可选此场。"),
    source("MULTI", "PC 官方实机，Multi 与理奈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3229260/ss_eb7699d922021570595d9ca2a7929e94acd94354.1920x1080.jpg?t=1782997867",
           "Multi 为左主，Rina 是左搭档，背景有粉色聚光；拼接光效与头像、顶部计时可见。",
           "只问看动画或搭配体验，不把角色绑定。"),
    source("MIS", "PC 官方实机，展会亮光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3229260/ss_fb81cfb9cf01af8193c130cafa1dd2f7932f3632.1920x1080.jpg?t=1782997867",
           "展会中神秘光效出现，双方头像和计时居前，Rathy 的小头像可见。",
           "不介绍施放方法。"),
    source("SAKURA", "PC 官方实机，樱花楼梯",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3229260/ss_c5360387a54438eb095a000538753bd3576b3565.1920x1080.jpg?t=1782997867",
           "主角 Chizuru、Karulau，小头像 Yu、Satsuki。背景有落樱、楼梯及看热闹的行人。",
           "只用人物、可见舞台和观看方式。"),
    source("MOON", "PC 官方实机，月下村落",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3229260/ss_31a943cea838f229f6659c9a99141ce84885d9e2.1920x1080.jpg?t=1782997867",
           "Karulau 与 Arawn 出战，Mizuki、Rathy 是搭档，背景是满月、窗光和石板。",
           "只用两组身份和画面，不宣称特定组合是最强。"),
]


GROUPS = [
    ("先选谁来主控", "角色熟悉度与跨作品好奇心", [
        ("三个世界同一页", "人物页同时摆着几部原作的面孔。第一局你会怎么选？",
         [("从自己喜欢的原作选一个主角", "r"), ("挑一个没读过原作的人试试", "w")], "STORE CAST"),
        ("哈克奥罗和Multi", "哈克奥罗与Multi 都能选。听过两人的名字，你想先试谁？",
         [("选戴面具的哈克奥罗，看看他在这里是什么样", "s"), ("选家庭机器人 Multi，看看她的画面动作", "a")], "CAST"),
        ("刚用过千鹤", "用柏木千鹤打过一局，下一局仍从主角区开始。你怎么挑？",
         [("留在千鹤身上，多熟悉一局", "t"), ("换樱花场里见过的卡露拉看看", "w")], "SAKURA"),
    ]),
    ("搭档另外选", "搭档选择围绕角色情感、变化和观察", [
        ("主角定了再选搭档", "主角选完，搭档还没定。你想凑哪一种组合？",
         [("挑自己认识的角色，想看两人同屏", "r"), ("试一个没搭过的，看看援护有什么不同", "b")], "STORY CAST"),
        ("白色相簿的两位歌手", "这局想带《白色相簿》的搭档。由绮和理奈里怎么选？",
         [("挑原作里更喜欢的那一位", "r"), ("先用自己还没见过援护动画的那位", "a")], "CAST MULTI"),
        ("卡露拉身边的小头像", "卡露拉打过一局，下一局想做个小改动。你改哪处？",
         [("只换搭档，看看援护画面怎么变", "b"), ("搭档留下，试另一个主控", "w")], "STORE MOON"),
    ]),
    ("两种操作方式", "安排操作负担与练习时间", [
        ("第一次设操作", "第一次选好主角和搭档，操作方式要选一种。你怎么开局？",
         [("先开简单模式，尽快玩一局", "pace_flexible"), ("用常规模式，愿意多花一局熟悉", "t")], "STORE STORY"),
        ("想给新朋友看", "朋友刚接触这作，你们想先玩好一小局。你准备怎么选？",
         [("用简单模式，先认识双方的人", "o"), ("先各自熟悉常规模式，再约一局", "t")], "EMOTE STORY"),
        ("换主角后的练习", "换了个不熟的角色，短时间内总觉得不顺手。你接下来选什么？",
         [("回训练，把常规操作练熟一点", "t"), ("换简单操作，先顺顺当当地玩完", "pace_flexible")], "MODES STORY"),
    ]),
    ("单人菜单走哪条", "在剧情或单人练习间确定目标", [
        ("一口气追幕后", "单人菜单开着，今晚时间不多。你先去哪？",
         [("走通常剧情，接着追查幕后人物", "s"), ("先进训练试一对新角色", "b")], "STORY MODES"),
        ("另一套故事可进", "小故事已经能选了，想再看一个人。你会看谁？",
         [("选自己最喜欢的，想知道他的单独故事", "r"), ("换通常剧情里不太熟悉的人，看看新对白", "s")], "STORY"),
        ("常规故事打了一半", "普通剧情已经看了一些，还想再玩十分钟。你会怎么安排？",
         [("留在这条故事，把眼前这一段看完", "s"), ("先换分数挑战，看看能不能超过自己", "k")], "STORY MODES"),
    ]),
    ("头顶的情绪提示", "选聚焦人物脸和底栏数值的不同读法", [
        ("头像环变了", "开场后，主角头像外的环变了颜色。你先留意什么？",
         [("看头像表情有没有一起变", "f"), ("看场上的人物，继续跟着画面走", "a")], "EMOTE HUD EXPO"),
        ("两个头像不会看错", "主角头像、搭档小头像都亮在上面。你把哪块当参照？",
         [("一直看主角表情的变化", "f"), ("先认小头像，等那位搭档出现", "r")], "HUD MOON"),
        ("倒计时旁边", "樱花楼梯那局只剩半分钟，你还能留意一个地方。看哪？",
         [("顶上倒计时，等结果出来", "q"), ("头像外环，看看角色现在的情绪", "f")], "SAKURA HUD"),
    ]),
    ("动画怎么感受", "投入在当前演出或优先核对角色反馈", [
        ("粉色光突然铺开", "Multi 那局突然亮起一大片粉色特效。你先看哪儿？",
         [("看人物在光里怎么动", "a"), ("看看小头像，认一下刚出现的搭档是谁", "navigation_information_review")], "MULTI HUD"),
        ("Comic Party 光效多", "展会场上又闪光又跳数字。你想怎么跟这一段？",
         [("先认出前面动起来的主角和搭档", "r"), ("意外来了就盯上方数条，看局面怎么变", "f")], "EXPO MIS HUD"),
        ("Splash Arts出现", "第一次遇见一段 Splash Arts 大演出。你怎么接着玩？",
         [("下局还用这人，看看能不能再见到这个演出", "t"), ("换个人，想看不一样的动画", "a")], "EMOTE STORE"),
    ]),
    ("短练习怎么用", "练同一项、换角色或追一个分数目标", [
        ("训练只留五分钟", "训练里只有五分钟，主角和搭档都选好了。你先熟悉谁？",
         [("只熟悉主角的画面节奏", "t"), ("把搭档也叫上来，看看两个人衔接得怎样", "b")], "MODES STORY"),
        ("分数卡在这里", "分数挑战一次没超过自己的成绩，只有一局时间。你会怎么做？",
         [("原搭配再试一次，争取过旧分数", "k"), ("换位没试过的搭档，看看会有什么差别", "b")], "MODES STORE"),
        ("同一个对手再见", "单人又见到同一个人物，第一次没认全他。你怎么观察？",
         [("留在本角色上，看清对手的头像和表情", "f"), ("下次换那个角色，体验换一边什么样", "w")], "HUD STORY"),
    ]),
    ("停在下一局之前", "在不同游戏栏目间安排最后一段体验", [
        ("故事刚走完一段", "剧情刚看完一段，今天还有一小会儿。下一步去哪？",
         [("去画廊，看看手头能够浏览的画面", "c"), ("回人物选择，给原来那位换一个搭档", "b")], "STORY MODES"),
        ("还想用熟悉组合", "主角和搭档挺顺手，你想留着再玩一回。接下来做什么？",
         [("进单人剧情，想看他们再遇到什么人", "s"), ("进分数挑战，给这套搭配留个成绩", "k")], "MODES STORY"),
        ("想看人物新面孔", "剧情里认出一位别的原作角色，你下一局有什么打算？",
         [("下局选那位主角，去看他的剧情", "s"), ("先换个搭档，看新组合在场上是什么样", "b")], "STORY CAST"),
    ]),
    ("角色串场的印象", "回看跨系列人物在一起的感受", [
        ("最不像一组的两个人", "这作把不同系列的人放到一场。什么让你记得比较清楚？",
         [("明明来自两个世界，站在一起却挺有意思", "s"), ("这两个人刚好都是我喜欢的角色", "r")], "STORE STORY"),
        ("主角与搭档的惊喜", "回想选主角以外的搭档，你最喜欢哪一点？",
         [("可以搭一对按原作根本见不到的人", "i"), ("有些只当搭档的人也能在屏幕上亮相", "r")], "STORY CAST"),
        ("由绮和理奈之间", "见过由绮或理奈来支援后，什么印象留下来了？",
         [("熟悉的白色相簿人物换场出现", "r"), ("原来的歌手形象搬进了格斗画面", "a")], "CAST MULTI"),
    ]),
    ("几处背景记住哪里", "回想场景美术及地标与角色的结合", [
        ("走进Comic Party", "回想 Comic Party 会场，你现在还记得什么？",
         [("摊位和观众，好像真有一场展会在旁边", "a"), ("这么多不同作品的人能在一个地方见面", "s")], "EXPO MIS"),
        ("樱花楼梯", "樱花落满楼梯那局，你先想起什么画面？",
         [("花瓣颜色和坐在台阶上的路人", "a"), ("自己选的两位人物第一次在这站到一起", "r")], "SAKURA"),
        ("夜里那轮月亮", "回想月下村落，哪个印象容易留下来？",
         [("亮窗、石板和后面那轮满月", "a"), ("村里看见阿隆与卡露拉同框的感觉", "s")], "MOON"),
    ]),
    ("单人内容的回味", "回看剧情和分数之外的继续动机", [
        ("追到幕后之前", "玩过通常剧情后，哪一点比较想继续看？",
         [("想知道把大家聚到一起的幕后缘由", "s"), ("想再换个人，看看他怎么走这一趟", "r")], "STORY"),
        ("分数挑战之后", "回想一次分数挑战，让你愿意再打一轮的是什么？",
         [("这一趟看到成绩，想再涨一点", "k"), ("想用另一个搭档，把过程打出不同的样子", "b")], "MODES STORY"),
        ("小故事看完一个", "看过某一位的小故事之后，哪件事更想做？",
         [("找另一个角色的单独剧情看看", "s"), ("回画廊，看看现有的场景和角色图", "c")], "STORY MODES"),
    ]),
    ("屏幕反馈和操作手感", "回顾角色表情、伙伴动画和操作适应", [
        ("主角头像的变化", "你玩了几场才留意到，头像表情会变。什么更好记？",
         [("能从表情知道角色现在好不好受", "f"), ("用立绘脸色来讲情绪的做法很有意思", "a")], "EMOTE HUD"),
        ("简单模式的第一局", "如果用过简单模式，回想当时觉得哪里最好？",
         [("可以少花点时间熟悉按法，接着玩", "pace_flexible"), ("有了余力去看同屏的是哪两位人物", "r")], "STORE STORY"),
        ("习惯动手观察", "用惯一个主角后，什么最能说明你熟悉这作了？",
         [("主角和小头像一闪，就知道是谁在帮忙", "f"), ("换个搭档也能很快摸到有趣的新感觉", "b")], "HUD CAST"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AQPAZS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AQPAZ_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅问电子游戏菜单、动画、角色与反馈选择，实际答卷取决于已经见到的情境。不推断具体招式和联机、匹配状态。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="aquapazzasteam", title="AQUAPAZZA -AQUAPLUS梦幻对决-", game_ids=["steam-3229260"],
    scope="AQUAPLUS、DMM GAMES 和 Shiravune 的 Steam App 3229260 Windows 正式版，2025 年 9 月发行，支持繁体中文界面及字幕。围绕两套剧情、搭档、操作模式、表情环和地图画面。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中商店标题为 AQUAPAZZA -AQUAPLUS梦幻对决-，游戏正文据发行方 / Steam 语言表有繁中、日文和英文。",
        "PC 正式版含原街机剧情和追加小故事。问卷未继承街机投币规则、PS3 商店/联网或发售初版连线前置。2026-02-09 官方更新明确可离线运行。",
        "题面强调普通开局、已选搭档、界面与剧情。小故事、画廊或训练不熟时可换普通单人情境。",
    ],
    modes=[dict(id='default', label="AQUAPAZZA -AQUAPLUS梦幻对决- · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
