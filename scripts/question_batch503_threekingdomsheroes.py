"""三国志潜龙在渊 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'QIANLONG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《三国志潜龙在渊》简中正式本体",
           "https://store.steampowered.com/app/3108790/?l=schinese",
           "青衣工作室 Steam Windows 单人，赵云、云禄、飞燕；拜师童渊，十章名目，博望石阵、蛇蟠古阵、冥灵之树、命格与装备，谜题。",
           "只采用原生 Steam 本体；手机是另一个入口。"),
    source("NEWS", "青衣工作室 Steam 正式版更新",
           "https://steamcommunity.com/app/3108790/allnews/?l=czech",
           "1.3.3 明确九、十章和可浏览的手绘地区图；之前公告确认推荐装备、棋谜、加速对白和收集，公告目录列 1.3.5。",
           "仅采用已实装内容，地图与后章依实玩切换。"),
    source("DEV", "青衣工作室《三国志潜龙在渊》PC 作品介绍",
           "https://www.taptap.cn/app/766793",
           "开发者电脑/主机条目与 Steam 联动，十章与赵云路线、各探索地、冒险和人物。",
           "不使用其他手机版的操作、章节进度或内容。"),
    source("ROSTER", "官方界面：赵云、云禄、罗敷和飞燕",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_6a9e31909cb7f894e99d8e40145dbe6436613510.1920x1080.jpg?t=1755934647",
           "四张头像、各人三色栏，以及队伍、见闻、道具、装备、设置和记录菜单。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("GEAR", "官方界面：赵云装备预览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_10ac1b1611ebb5b2fd54f20445ccd9a9ea1e251a.1920x1080.jpg?t=1755934647",
           "装备、推荐、清空、完成选项及左右各项对比，含饰物、宝物、命格。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("CANAL", "官方实机：蓝水渠的城镇",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_5d7fce341daed83179ef2dbecf59a6e9c0665800.1920x1080.jpg?t=1755934647",
           "明蓝水渠、黄屋顶入口、屋上武、酒字牌与绿地人物。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("PATH", "官方实机：山道中石门",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_c8eb530db6379ec704dcc6f25f00357652108c7f.1920x1080.jpg?t=1755934647",
           "山石和草地、浅色岔口通到黄屋顶石门，人物队列。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("TREE", "官方实机：冥灵之树",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_9ca2d3106ba0aa29b161137ff3fcb6b04d710411.1920x1080.jpg?t=1755934647",
           "大树前树洞、绿地、两侧林子、玩家排成一线。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("MOON", "官方实机：蓝白月形墙饰",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_f90df57ecf8220f4f0da7d10b123b1f50863ec25.1920x1080.jpg?t=1755934647",
           "蓝白厅室、水纹、月形墙饰、中央有紫色发光物。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
    source("LIU", "官方实机：刘备圆纹对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3108790/ss_92f45fd24adba60749b42503a68ab1baf506ecb0.1920x1080.jpg?t=1755934647",
           "蓝水画面、两人间圆纹、刘备头像和普通对话。",
           "同 App 的原生 PC 正式版官方截图，以可见角色、地形与 UI 为准。"),
]


GROUPS = [
    ("赵云从哪开头", "用角色视角和首章剧情取舍", [
        ("要拜童渊", "开头走到拜师童渊，你最想先弄懂什么？",
         [("童渊怎么看这个徒弟", "s"), ("拜师以后自己能做点什么", "q")], "PC DEV"),
        ("赵云是主角", "刚进《潜龙在渊》章，你更想看？",
         [("赵云从哪一步开始", "r"), ("附近的像素地图都能去哪", "w")], "PC"),
        ("一段刘备对白", "刘备头像一出来，说起一位久闻的人。",
         [("先把他介绍的来由读完", "s"), ("看看圆纹和两人的画面", "a")], "LIU"),
    ]),
    ("看队里的人", "以队伍名单、立绘和分页取舍", [
        ("四张头像", "队伍里看到云禄、罗敷和飞燕，你先看谁？",
         [("点开刚想多了解的一位", "r"), ("看这阵子自己常用的那位", "t")], "ROSTER PC"),
        ("看见闻还是队伍", "读完一段话，菜单里见闻和队伍都能开。",
         [("先翻见闻", "s"), ("先看各人的状态", "management_status_review")], "ROSTER"),
        ("三道彩色条", "四张头像下面各有三条颜色，你先看？",
         [("弄明白哪项数字在变化", "p"), ("看看喜欢那张人的画法", "a")], "ROSTER"),
    ]),
    ("一物怎么安在游戏里", "在独有虚构槽和物件之间挑", [
        ("推荐还是对比", "给赵云换装，推荐和数字预览都能看。",
         [("先看看系统推荐了什么", "navigation_information_review"), ("自己挑两件看预览", "b")], "GEAR NEWS"),
        ("来了一个命格", "得了新命格，你更想做什么？",
         [("看看放进去有什么变动", "b"), ("先把它留在收来的物件里", "c")], "PC GEAR"),
        ("典籍先放哪", "拿到一本新的游戏典籍，你会？",
         [("先看看书的名字和说明", "s"), ("看看能装给哪一位角色", "b")], "PC GEAR"),
    ]),
    ("像素城里的路", "从官方 PC 画面的可能去处抉择", [
        ("水渠边见店", "城里水渠边能看到挂「酒」字的屋，你会？",
         [("进去看看有谁", "r"), ("沿渠再走一小段", "w")], "CANAL PC"),
        ("黄屋顶石门", "走到山道岔口，看见黄屋顶石门。",
         [("先去认一认门那边是什么", "w"), ("先处理手头的章节目标", "q")], "PATH PC"),
        ("有了手绘地图", "拿到一张地区手绘图，你先看？",
         [("先找自己现在在哪一带", "navigation_information_review"), ("看看有哪些地名还没去过", "w")], "NEWS"),
    ]),
    ("主线暂时停在哪", "实际普通和后段地图各有入口", [
        ("到冥灵之树下", "队伍排到树洞前，你先做什么？",
         [("进去看看树里是什么", "w"), ("接着办还没做完的主线", "q")], "TREE PC"),
        ("去看蛇蟠古阵", "听说马良困在蛇蟠古阵，你会？",
         [("想跟着马良那段故事走", "s"), ("先查一下这地方在哪", "navigation_information_review")], "PC"),
        ("蓝白厅中", "进到有月形墙饰的一厅，你先看？",
         [("看看中间那点紫光", "a"), ("先把这间房能走的路认清", "w")], "MOON"),
    ]),
    ("遇到新线索", "真实棋题与普通界面的替换", [
        ("李将军棋题", "碰见李将军的五子连珠，你更愿意？",
         [("自己盯棋盘试到明白", "p"), ("留意李将军对此怎么说", "r")], "PC"),
        ("飞燕九宫", "飞燕认出了九宫图，你先做什么？",
         [("听听她是怎么认出的", "s"), ("自己认一遍格子和线索", "p")], "PC"),
        ("城镇两块牌", "过蓝渠后，一间屋挂「酒」，另一间挂「武」。",
         [("都走一遍看看哪间还有人", "w"), ("先朝自己更熟的那块牌子走", "t")], "CANAL"),
    ]),
    ("地图以外还有什么", "保留不去幻境也可回答的普通菜单", [
        ("城镇里的见闻", "刚从「酒」字旁走出来，你想做什么？",
         [("沿着蓝渠去另一个路口", "w"), ("翻见闻看看有什么要记的", "game_recording")], "CANAL ROSTER"),
        ("藏的机关暗格", "自由探索时还有暗格没查，你会？",
         [("把看到的角落多看一遍", "c"), ("先走剧情目标", "q")], "PC"),
        ("打开道具页", "队伍面板顶上的道具和装备都在，你先开？",
         [("看看新进包的东西", "c"), ("把常用人的装备看顺", "b")], "ROSTER GEAR"),
    ]),
    ("当时怎么接着玩", "进度、配装和文字速度都是可见选项", [
        ("准备看下一章", "玩到一个章末，你还想做件事。",
         [("看看下章一开头发生了什么", "s"), ("先把道具和命格整理好", "y")], "PC ROSTER"),
        ("对白快还是慢", "用过对白加速时，你一般怎么用？",
         [("已经读明白了就加速", "pace_flexible"), ("想看清角色说法时就原速", "s")], "NEWS PC"),
        ("装备还没定", "装备预览打开了，你想接着玩。",
         [("把现在的组合定下来", "b"), ("先退出页面接着看故事", "q")], "GEAR PC"),
    ]),
    ("回想具体角色", "从赵云、队友到对白回看", [
        ("童渊后来想起", "回想拜童渊那段，记得哪件事？",
         [("师徒是怎么开始的", "s"), ("赵云后来练出自己的样子", "g")], "PC"),
        ("飞燕图案", "回想飞燕谈九宫图时，你印象更深？",
         [("飞燕说自己认得这张图", "r"), ("九宫图本身要怎么看", "p")], "PC"),
        ("四人头像留下", "想起队伍那几张头像，你更记得？",
         [("各人的立绘一眼能认", "a"), ("过程中队伍变了哪些人", "y")], "ROSTER"),
    ]),
    ("回想自己逛过哪", "普通地图、树、蓝白场景的不同记忆", [
        ("水渠边的像素城", "想起有蓝水渠的城，你先想到？",
         [("屋顶和河一蓝一黄", "a"), ("哪些地方我第一次认了路", "w")], "CANAL"),
        ("树洞太大", "回想站在冥灵之树下，印象深的是？",
         [("树洞让角色显得很小", "a"), ("进去果然有新去处", "w")], "TREE PC"),
        ("蓝白厅中心", "想起这间蓝白厅，你还记得什么？",
         [("墙上圆月和中间紫光", "a"), ("刚进去时想往哪走", "w")], "MOON"),
    ]),
    ("回想完成或理解什么", "分开棋题、数值和地图的真实反馈", [
        ("玩过五子棋", "玩过李将军的棋题后，你记得？",
         [("自己看懂局面的一刻", "p"), ("将军跟赵云说话的样子", "r")], "PC"),
        ("从推荐改配", "回想换过的赵云装备，你更喜欢哪步？",
         [("看预览里的数字前后变化", "feedback_engine"), ("找自己喜欢的一套搭配", "b")], "GEAR NEWS"),
        ("顺过一张地图", "回想弄清一带的路，有意思的是？",
         [("在手绘图上认出几个地名", "p"), ("实际走到了没想过的地方", "w")], "NEWS PC"),
    ]),
    ("回想想再读什么", "让剧情兴趣、养成和不同美术分开", [
        ("问起这个赵云", "朋友问这个赵云和他印象里哪儿不同。",
         [("我会讲从拜师开始的故事", "s"), ("我会说自己养的是哪一种赵云", "g")], "PC"),
        ("手绘还是人物", "只留本作的一张图，你会选哪张？",
         [("能串起一段故事的地图", "w"), ("几个同行人物的立绘", "a")], "NEWS ROSTER"),
        ("从卧龙到下章", "若走过《卧龙之志》，你还回味哪样？",
         [("那些没见过的人是怎么认识的", "s"), ("玩的时候还有哪里想多逛", "w")], "PC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'QIANLONGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'QIANLONG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只反映游戏中会留意的故事、人物、谜面和界面，不评价现实行事、军事或历史能力。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="qianlongzaiyuansteam", title="三国志潜龙在渊", game_ids=["steam-3108790"],
    scope="青衣工作室公开发行的 Steam Windows 单人本体，赵云主视角、章节、手绘地图、命格物件及虚构谜题",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam Windows 公开 2025-03-27，正式简中《三国志潜龙在渊》，英文 Steam 名 Three Kingdoms Heroes。界面题签可见《三国之潜龙在渊》，手机同名入口分开。",
        "Steam 1.3.3 公告公开章九章十、区域手绘图和界面改进，官方社区同时列 2025-11-30 的 1.3.5；后章替换可回到拜童渊、城镇和常见菜单。",
        "不混光荣三国志编号，不采用现实战术与武器操作，谜面不公布解法。",
    ],
    modes=[dict(id='default', label="三国志潜龙在渊 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
