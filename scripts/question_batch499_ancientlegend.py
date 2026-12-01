"""刀剑封魔录外传：上古传说 Steam 原版移植专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DAOWAI_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《刀剑封魔录外传：上古传说》简中移植本体",
           "https://store.steampowered.com/app/2924510/?l=schinese",
           "Windows 单人原版移植，瓦当镇、纣魔事件后四十年、沈万山、怪医、蚩尤元神、长老和隐藏人物，地图有雨雪风电与光影。",
           "原作 Windows 的正式 Steam 转移发行；不是本篇、网游或重制。"),
    source("PIXEL", "像素软件原厂《上古传说》说明",
           "https://www.pixelgame.net/pixelsoft/site/sgcs",
           "区别前篇，外传新做南方雨林、村寨、古城、寺庙和湖泊的场景。",
           "原版素材说明，同 Steam 移植的明确版本关系交叉核对。"),
    source("HIST", "像素软件公开转让说明书《上古传说》",
           "https://pdf.dfcfw.com/pdf/H2_AN201602260013622256_1.pdf#page=62",
           "开发公司公开文件明确 2003 年原始外传开发和发行史。",
           "只用于稳定识别作品，不用经营数据。"),
    source("PLAY", "《上古传说》原版首幕及支线实玩记录",
           "https://games.sina.com.cn/handbook/2004/02/12508.shtml",
           "瓦当镇见泊祁与沈云，聚义庄和落马坡、隐峰山与玲珑心，蜀水支线、芭蕉村、明光寺和日落河，后段故事分叉。",
           "2004 年原版玩家流程，Steam 说明为原版移植。仅采用剧情、早期地图和游戏内物品，不转载做法或其余细节。", "firsthand"),
    source("VIDEO", "原版《上古传说》第一章劫缘实录",
           "https://www.youtube.com/watch?v=MqUREEvwV0U",
           "初章瓦当镇、沈万山和 40 年后的延续关系。",
           "2019 年旧版画面作为原版验证，不主张 Steam 改进与录像相同。", "firsthand"),
    source("TOWN", "官方实机：瓦当镇木屋旁",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924510/c974033808d20c53be37a625370a8b250fc86935/ss_c974033808d20c53be37a625370a8b250fc86935.1920x1080.jpg?t=1764571813",
           "斜向视角的屋瓦、木车、石板路、普通 NPC 对话框、右上小地图。",
           "2025 Steam 官方原版移植实机，只用对应的虚构场景和 UI。"),
    source("SKILL", "官方实机：技能面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924510/a64740377469f8096ee3b598ffef28e08fd30a1a/ss_a64740377469f8096ee3b598ffef28e08fd30a1a.1920x1080.jpg?t=1764571813",
           "树林、右侧竖向图标面板，标签有不同等级、火光和图案。",
           "2025 Steam 官方原版移植实机，只用对应的虚构场景和 UI。"),
    source("PORTAL", "官方实机：高栅栏与蓝色光门",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924510/3605e9bd719ca8f8c24077864010e633b4d4d47b/ss_3605e9bd719ca8f8c24077864010e633b4d4d47b.1920x1080.jpg?t=1764571813",
           "成列木栅栏、站在路上的人物、蓝色光门与右上方地图。",
           "2025 Steam 官方原版移植实机，只用对应的虚构场景和 UI。"),
    source("MAP", "官方实机：手绘章节地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924510/de6b2f27f885f99509a75a82ab6b5534dc177cd9/ss_de6b2f27f885f99509a75a82ab6b5534dc177cd9.1920x1080.jpg?t=1764571813",
           "上沿三块章节标签，画出一片山、水、村落和浅色路线。",
           "2025 Steam 官方原版移植实机，只用对应的虚构场景和 UI。"),
    source("GREEN", "官方实机：青色石地与火光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924510/ceb8e91a045bd6c8c07d4c8bdd2066c60eec4363/ss_ceb8e91a045bd6c8c07d4c8bdd2066c60eec4363.1920x1080.jpg?t=1764571813",
           "冷绿色石板与亮黄游戏特效，右上小地图。",
           "2025 Steam 官方原版移植实机，只用对应的虚构场景和 UI。"),
]


GROUPS = [
    ("瓦当镇的开头", "用外传开篇人物和版本背景定位短行动", [
        ("怪医泊祁", "在瓦当镇第一次见泊祁，你更想先做？",
         [("听他说这地方出了什么事", "s"), ("先绕镇走一圈", "w")], "PC PLAY"),
        ("沈云在镇上", "沈云说起还没回来的爷爷，你接着想？",
         [("问清楚这家人发生了什么", "s"), ("按她提到的方向往外去", "q")], "PLAY"),
        ("四十年过去", "序幕交代原来的故事已过去四十年，你想？",
         [("看看老英雄如今是什么样", "r"), ("自己先认认现在的瓦当镇", "w")], "PC VIDEO"),
    ]),
    ("开档选谁", "根据移植版职业志趣，而非现实格斗", [
        ("剑客还是长老", "头回选人，剑客和外传长老都能开档。",
         [("用剑客先把基本界面摸熟", "t"), ("用长老看看外传新增的人", "i")], "PC"),
        ("双刀女侠出现", "选角色时看到双刀女侠，你先看？",
         [("看看角色的性格和造型", "r"), ("看看面板里的属性特点", "navigation_information_review")], "PC"),
        ("下一个开档", "一位角色已玩顺，再开你更想怎么选？",
         [("接着沿用他补完早期地图", "w"), ("换另一个可见的主角", "i")], "PC"),
    ]),
    ("镇口地图怎么绕", "早期实图和区域名下做自己的取舍", [
        ("木车边到哪", "瓦当镇走到木车边，你先做什么？",
         [("看木屋边有没有人能对话", "r"), ("抬眼认一认右上小地图", "navigation_information_review")], "TOWN"),
        ("先看聚义庄", "出镇到聚义庄，你更想先干什么？",
         [("认认这片地方长什么样", "w"), ("沿当前任务找落马坡", "q")], "PLAY"),
        ("摊开手绘图", "章地图一开，山、水和村都挤在眼前。",
         [("看看几个地名怎么连起来", "p"), ("先找还有哪片山想去看看", "w")], "MAP"),
    ]),
    ("换景后的第一眼", "只依据实景颜色、地图和游玩时段信息", [
        ("石板有两种光", "看到青石地上亮出一片黄光，你会？",
         [("看冷暖色碰在一起的效果", "a"), ("先把小地图上的位置认清", "navigation_information_review")], "GREEN"),
        ("蓝色光门", "看到高栅栏里面那道蓝光，你先看？",
         [("看看旁边界面有没有地点提示", "navigation_information_review"), ("看清蓝光和栅栏的轮廓", "a")], "PORTAL"),
        ("雨雪换景", "走出一段，游戏里的天色或天气有变化。",
         [("慢一点看看景色改变", "h"), ("接着办完手上要去的事", "q")], "PC"),
    ]),
    ("游戏养成面板", "只写游戏数值、图案和道具的短选择", [
        ("几列技能图", "技能面板摊开不少图案，你先看？",
         [("读想养的一栏当前状态", "management_status_review"), ("找个没见过的图案看说明", "i")], "SKILL"),
        ("背包里新东西", "发现一颗虚构宝石，你打算？",
         [("先留着和以前的收藏放一起", "c"), ("看看可放进哪个镶嵌位置", "b")], "PLAY"),
        ("蜀水支线", "村里铁匠提到要蜀水，你会？",
         [("打算先去做这条支线", "q"), ("先处理当前情节的下一站", "s")], "PLAY"),
    ]),
    ("听谁讲故事", "覆盖早期与后续跨章不同 NPC，不引战术", [
        ("提起封魔剑神", "泊祁讲到四十年前的封魔剑神，你想？",
         [("先去隐峰山听当年的人讲", "s"), ("留一会儿再找镇里的人聊", "r")], "PLAY PC"),
        ("玲珑心交到手上", "隐峰山那段玲珑心的剧情后，你先留意？",
         [("想想老英雄为什么愿意给它", "s"), ("看看它在游戏物品里怎么写", "c")], "PLAY"),
        ("芭蕉村新的落脚", "进过芭蕉村后，你想先看哪类？",
         [("先听同行的人说接下来去哪", "s"), ("自己绕一绕南边这座村", "w")], "PLAY PIXEL"),
    ]),
    ("想继续这一幕吗", "手绘图、地名和普通村里差事支撑短决定", [
        ("现在地图的一角", "手绘图上有间村落还没碰过，你会？",
         [("专门找这处看看", "w"), ("先沿手头路线把这一段走完", "q")], "MAP"),
        ("铁蛋的消息", "听见有人正在找铁蛋，你要先做什么？",
         [("先追这条小支线", "q"), ("记下它，办完正走的剧情再回", "pace_flexible")], "PLAY"),
        ("日落河与断桥", "到了日落河见到断桥，你先做哪步？",
         [("回去问村里谁还知道怎么回事", "r"), ("先把河边的场景看清", "w")], "PLAY"),
    ]),
    ("把手头事放哪儿", "不同进度可真实回答的另一个选择", [
        ("两行都值得读", "木屋边弹出新的 NPC 对白，你会？",
         [("让他说完，把故事接上", "s"), ("先看清哪条路自己还没走过", "w")], "TOWN PC"),
        ("同伴同行", "落马坡遇到沈万山之后，你更想？",
         [("跟故事走，听他接下来要去哪", "s"), ("留意你们会经过什么新地形", "w")], "PLAY"),
        ("仙魔故事收束前", "见到过后半段的立场选择，你怎么做？",
         [("顺着这人物一路走来的想法选", "r"), ("先把双方说法都想一遍", "p")], "PLAY"),
    ]),
    ("回想主角和同伴", "尽量取有明确首幕触点的人物", [
        ("怪医留过的话", "回想瓦当的怪医，你记得哪样？",
         [("他陆续交代出来的谜团", "s"), ("他在镇里很容易认出来", "r")], "PC PLAY"),
        ("沈万山的另一面", "想起外传里的沈万山，你记得什么？",
         [("四十年后他已经成了前辈", "s"), ("出现时就想跟他一起走", "r")], "PC VIDEO"),
        ("沈云说的话", "回想沈云提起爷爷，哪样让你记住？",
         [("家里人的口吻", "r"), ("它让我想认识瓦当之外的地点", "w")], "PLAY"),
    ]),
    ("回想地图怎么画", "由确实见过的气候和场景画面选有印象部分", [
        ("那张地图中间", "回想外传手绘地图，你最喜欢？",
         [("山和河像一张老画", "a"), ("地图能把这一幕的地点串起来", "w")], "MAP"),
        ("又到南方", "回到记忆里的芭蕉村一带，你记住？",
         [("北边到南边布景确实换了样", "a"), ("过了这里还有新地名可找", "w")], "PIXEL PLAY"),
        ("城里刚变天", "想起玩时光影换了一轮，你更记得？",
         [("有些地方一下子染上别的色", "a"), ("我那时继续赶着去下一个地点", "q")], "PC"),
    ]),
    ("回想成长的兴趣", "角色上手、图标、镶嵌这些亲历各自不同", [
        ("第一次玩长老", "你曾在外传用过长老，最有意思的？",
         [("一个新角色让开头有了新感觉", "i"), ("慢慢熟悉它自己的一套界面", "t")], "PC"),
        ("技能页什么时候常打开", "回想你翻技能页的那段，记住了？",
         [("慢慢把一项能力养起来", "g"), ("没选过的图案总想点开看", "i")], "SKILL PC"),
        ("有了新镶嵌孔", "你当时做过蜀水一类支线，更在意？",
         [("虚构镶嵌位置终于多一点", "g"), ("认识了一个有事相托的人", "r")], "PLAY"),
    ]),
    ("回想旧版的味道", "开篇美术、神话主题和支线各能作答", [
        ("瓦当一回头", "想起瓦当镇刚出门的画面，你先记起？",
         [("木屋和石板路的旧式画法", "a"), ("第一次摸清镇里的路", "w")], "TOWN"),
        ("蓝门亮过", "回想栅栏边出现的蓝门，留下什么？",
         [("蓝光衬得木墙特别暗", "a"), ("看了就想知道里面是什么地方", "w")], "PORTAL"),
        ("当年发生的事又来了", "回想本作的蚩尤传说，你最想接着聊？",
         [("当年的故事为何四十年后又回来", "s"), ("自己一路在神话地图上看见什么", "w")], "PC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DAOWAIS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DAOWAI_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解释玩家在这部神话虚构作品中的取舍，不涉及现实格斗、器具用法或做法。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="daojianshangguchuanshuosteam", title="刀剑封魔录外传：上古传说", game_ids=["steam-2924510"],
    scope="Steam 已发布的 Windows 单人原版移植《上古传说》；外传第一幕及之后的剧情、区域、虚构养成和美术",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "像素软件开发、欢乐百世发行的 2025-11-30 Steam 原版移植。原作约 2003 年，原厂简称《刀剑外传——上古传说》，玩家常简称《上古传说》或《刀外》。与前篇《刀剑封魔录》、网游分开。",
        "不同原版实录对开局照顾主角的人描述有简略差异。题面采用 Steam 的怪医、剧情中遇到沈万山与沈云，不编造谁先发话。所有后段地名和隐藏分支题都有开篇替换。",
        "非重制版。色彩、UI 与天气按本体媒体和原版玩家记录交叉验证，题目不提供具体战斗、镶嵌配方或任何现实技法。",
    ],
    modes=[dict(id='default', label="刀剑封魔录外传：上古传说 · Steam Windows 原版移植", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
