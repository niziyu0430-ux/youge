"""永恒战场 Steam Windows 历史正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ETERNALBATTLEFIELD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "永恒战场正式 Steam 简中商店",
           "https://store.steampowered.com/app/1193040/?l=schinese",
           "深圳幻境科技 Windows 简中正式版、2019 年；八分钟一局，赛前选种族英雄与六种兵团单位，局内可变更构成。",
           "Steam App 1193040 正式发行"),
    source("RULE", "发行商 Steam 正式英文规则",
           "https://store.steampowered.com/app/1193040/Eternal_Battlefield/?l=english",
           "四组双人、亡灵/精灵/人类、每个英雄和单位有冷却技能、地图中立目标和队友会合；基础兵团不靠升级，成长针对指挥单位。",
           "同一 App 的历史正式规则"),
    source("LOBBY", "发行方 Steam 大厅实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1193040/ss_5594b03899ee2f0c83ed3b26633693ce632d870a.1920x1080.jpg?t=1578625516",
           "大厅是白色城堡、狮首头饰英雄、普通与排位按键、军团和好友入口，左侧赛季徽章，顶部可见设置。",
           "正式 Steam 商店大厅截图"),
    source("LAVA", "发行方 Steam 炉火与树林实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1193040/ss_71aae50a31933ef0cb133c64662e2a11b1eb97ba.1920x1080.jpg?t=1578625516",
           "画面边缘熔岩、松林；白狮骑士长、蔷薇圣女等简中单位铭牌，可看队伍与生命状态。",
           "正式 Steam 商店游戏画面"),
    source("FX", "发行方 Steam 魔法实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1193040/ss_61a41bb41deef2418d050b04f3921f9217acf65e.1920x1080.jpg?t=1578625516",
           "画面同时有蓝紫闪电、大火、绿色血格、英雄名牌与明显的阵营卡通模型。",
           "正式 Steam 商店游戏画面"),
    source("PATCH", "永恒战场开发组正式 Steam 历史公告",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1193040&count=25&maxlength=0&feeds=steam_community_announcements",
           "首周正式版回应确认觉醒史诗单位仅额外出现一名且有单独血条；2020-01-09 更新明确好友邀请和段位匹配。",
           "同 App gid 2592316573889979543、2600199781638924124"),
    source("RUN", "2020 年 Windows 正式版实玩记录",
           "https://www.youtube.com/watch?v=_Xg08bo_i3M",
           "正式发布后实际线上 Windows PC 局；同 App Steam 视频部可交叉确认另一位玩家的 Versus Mode Ranked Match。",
           "归档视频；只用于历史正式版", "firsthand"),
    source("STATUS", "同 App Steam 连接反馈",
           "https://steamcommunity.com/app/1193040/discussions/",
           "不同年份多位玩家曾报告连接失败和找不到对局，未见本题包能核准的正式停服声明；历史体验维持独立。",
           "供问卷范围判定，不以留言当官方公告", "firsthand"),
]


GROUPS = [
    ("oldlobby", "回到曾见过的起始页面，先选一个入口", [
        ("normalorrank", "当时大厅有普通和排位，只够玩一场。你点哪个？",
         [("普通对局，自在试玩一个阵容", "pace_flexible"), ("排位，想知道自己打到哪", "k")], "LOBBY"),
        ("lobbycheck", "坐在城堡大厅里，军团和普通匹配都能点。你先点哪边？",
         [("先去军团，再瞧一眼六个格子", "b"), ("先进普通匹配，在这一局里慢慢熟悉", "t")], "LOBBY"),
        ("friendpage", "当时朋友也刚进城堡大厅。开局前，你会怎么安排？",
         [("先去好友页约这一局", "o"), ("自己先确认一下选的英雄", "r")], "LOBBY"),
    ]),
    ("firstloadout", "从三种族和六种单位选一个熟悉方式", [
        ("factionpick", "当时组第一队，人类、精灵、亡灵都能选。你最先比较什么？",
         [("三边英雄的技能说明", "p"), ("哪边的人物造型更合眼缘", "a")], "RULE"),
        ("sixslots", "出发前能带一位英雄和六种单位。最后一个格子，你会放谁？",
         [("放前几局用得熟的单位", "t"), ("放没搭过的，看看能玩出什么", "i")], "STEAM"),
        ("elfchange", "打过几场人类，换精灵选项了。你下一局怎么配？",
         [("试一个精灵英雄，从头熟悉这套", "r"), ("继续用人类，再微调一个兵团名额", "b")], "RULE"),
    ]),
    ("gameui", "读对局中醒目的反馈或图标", [
        ("healthvsleader", "法术一多，场上有点花。你当时先看什么？",
         [("带自己名字的英雄名牌", "navigation_information_review"), ("名牌旁的绿色生命格", "management_status_review")], "FX"),
        ("rarebar", "发现金色名牌那名史诗单位有单独血条。你会？",
         [("先认清它和普通单位有什么差别", "p"), ("照常看队伍整体，等局后再研究", "pace_flexible")], "PATCH"),
        ("skillready", "英雄和单位各有技能。一个图标还在冷却时，你当时怎么做？",
         [("切去留意另一项现在能用的", "management_status_review"), ("先看队友在做什么，再决定用不用", "o")], "RULE"),
    ]),
    ("matchdialogue", "在真实双人游戏场景中决定怎么沟通", [
        ("choosefriend", "旧版双人一队，刚和朋友排进去。你开局先聊什么？",
         [("互相说一下选的英雄", "r"), ("跟对方约个能在地图上认出的地点", "o")], "RULE"),
        ("firstpair", "当时和没一起玩过的队友开局。你会怎么来？",
         [("先看看各自带了什么单位", "b"), ("先跟对方打个招呼，走起来再熟悉", "o")], "RULE"),
        ("neutralarea", "玩过的那局你和队友各走一边，地图上有中立目标。你先做什么？",
         [("说一声自己打算去哪个目标", "o"), ("先看中立目标旁已经出现了什么图标", "navigation_information_review")], "RULE"),
    ]),
    ("rework", "在调配和保持既有军团中决定", [
        ("duringlineup", "一局中还能改军团构成。刚发现一类不好用，你会？",
         [("早点换一种，试试场上有什么变化", "i"), ("留原来的，先把这一局打完再判断", "f")], "STEAM"),
        ("magesknights", "一个位置想在法师和骑士里选。你当时会先查什么？",
         [("法师的火球在游戏里铺开是什么样", "a"), ("骑士跟自己常用英雄配起来怎样", "b")], "RULE"),
        ("focusleader", "弄明白成长主要在英雄上之后，你当时怎么分时间？",
         [("多研究养同一位英雄带来的变化", "g"), ("用现在的英雄，花时间换不同的编组", "b")], "RULE"),
    ]),
    ("matchpace", "按一局八分钟和普通/排位设节奏", [
        ("shortperiod", "那天只够玩一局八分钟比赛。你当时想试什么？",
         [("整局专心用一位刚认熟的英雄", "t"), ("用一套和平时不一样的军团", "i")], "STEAM"),
        ("rankafterloss", "当时刚打完一场排位，还想打一回。你怎么选？",
         [("继续排位，按刚才的发现再试", "k"), ("改去普通场试一个新英雄", "i")], "LOBBY"),
        ("badgelobby", "回到大厅看见赛季徽章栏。你先做什么？",
         [("看一下这个阶段攒了几个", "c"), ("先进军团页，把目前这套再看一遍", "b")], "LOBBY"),
    ]),
    ("terrain", "在不同虚构背景中选择注意点", [
        ("forestedge", "匹配到熔岩边的树林。你最先留意什么？",
         [("树从地面挡住了哪些画面", "p"), ("认一认场上白狮骑士长的模型", "a")], "LAVA"),
        ("magicfocus", "两边同时出蓝紫电光和大火。你那一刻先看哪处？",
         [("认清哪段是自己看到的技能动画", "f"), ("看英雄名牌还在哪个位置", "navigation_information_review")], "FX"),
        ("castleportrait", "当时回大厅，狮首英雄站在白城前。你先看哪里？",
         [("看旗帜和城门的背景细节", "a"), ("看英雄，想想下局还选不选他", "r")], "LOBBY"),
    ]),
    ("experiment", "用下一局验证一次确切变化", [
        ("newteam", "那天换过一种单位，你会怎么判断这次换对没有？",
         [("下一局其他位置照旧，只比较这一格", "f"), ("再换一个相关单位，试试两者一起", "i")], "STEAM"),
        ("coldtimer", "那一局同时带了两种常用技能。你更想练什么？",
         [("先弄清每个图标什么时候会亮", "p"), ("练习在八分钟的一局里多用几次", "t")], "RULE"),
        ("profile", "当时打几局后可以回大厅看个人段位。你会？",
         [("看段位有没有动，再决定下场", "k"), ("回好友页找一起玩过的人", "o")], "LOBBY"),
    ]),
    ("rememberlook", "回想最有印象的奇幻画面", [
        ("remembercastle", "想起旧版大厅，你印象最深的是？",
         [("披红斗篷、带狮头的英雄", "r"), ("白城外墙和一整排蓝旗", "a")], "LOBBY"),
        ("rememberlava", "当时看到地面烧得发橙，什么留在印象里？",
         [("松树贴着熔岩的颜色反差", "a"), ("就在那片地方找到了自己的队友", "o")], "LAVA"),
        ("rememberfx", "回想大型法术同时亮起来，你记得什么？",
         [("蓝紫闪光在屏幕上铺成一片", "a"), ("自己当时还找得到英雄名牌", "f")], "FX"),
    ]),
    ("rememberteam", "回顾曾经的双人或模式体验", [
        ("rememberend", "回想四队双人局，哪件事让你最开心？",
         [("打到最后还剩你们这队", "k"), ("不用说太多，队友也知道你想去哪", "o")], "RULE"),
        ("rememberqueue", "回到当时的大厅，你最惦记哪个选项？",
         [("普通对局里的自由试阵容", "i"), ("排位里一点点往上打", "k")], "LOBBY"),
        ("rememberfew", "想起一局快打完时，你最容易回想什么？",
         [("只够再试一个想用的游戏技能", "t"), ("跟队友互相看着名字找位置", "o")], "RULE"),
    ]),
    ("rememberbuild", "回想选择英雄或编组带来的满足", [
        ("rememberfaction", "回想第一次在三族里选人，最吸引你的是什么？",
         [("那个英雄本身的设定", "r"), ("光看界面就想比一比三套组合", "b")], "RULE"),
        ("rememberone", "记得带过的一个额外史诗单位吗？你更在意什么？",
         [("那个单位的外形和独立名牌", "a"), ("发现它怎么加进了原来那组", "y")], "PATCH"),
        ("remembersix", "回想配完一位英雄和六种单位，什么最满意？",
         [("它们看起来就是我想玩的队伍", "b"), ("终于把之前没试过的几种一起带进去了", "i")], "STEAM"),
    ]),
    ("rememberround", "回想旧对局后愿意再玩一次的原因", [
        ("rememberparty", "如果回想当时和熟人配对的一局，你更想找回什么？",
         [("一边聊一边熟悉双方的英雄", "o"), ("一起打完整场、看看最后结果", "q")], "RULE"),
        ("rememberlevel", "旧版中用熟一位英雄后，哪种进步最有感？",
         [("知道哪一项技能已能用", "t"), ("英雄的成长终于看得出来", "g")], "RULE"),
        ("rememberpc", "想起以前一场实际玩过的 PC 对局，哪点最留得住？",
         [("很快就有一整盘结果", "q"), ("局上每队出现的魔法效果都不同", "a")], "RUN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ETERNALBATTLEFIELDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ETERNALBATTLEFIELD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只核 Steam App 1193040。官方商店标签依然可见，近年同 App 玩家反馈无法连接，未取得当下各地区连接可用证据。问卷回顾旧体验，不把同名手游、未上线规划、当前匹配或任何购买/抽取作为前提。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="eternalbattlefieldsteam", title="永恒战场", game_ids=["steam-1193040"],
    scope="深圳幻境科技 2019 年正式发布的 Steam 多人军团游戏。题面使用曾经玩过 PC 正式版时的个人体验，包括军团设置、匹配菜单和虚构赛场。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "四组双人和八分钟是历史版本商店规则。题中匹配、好友与赛季只写已存在的入口，按当时条件作答。",
        "战场只涉及卡通法术、数值、编组 UI、地图美术与队友沟通。",
    ],
    modes=[dict(id='default', label="永恒战场 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
