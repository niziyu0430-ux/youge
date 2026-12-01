"""Dedicated questionnaire for BatteryStaple Games' original Windows 20XX."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/322110/20XX/?l=schinese'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/322110'
GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=715566689'
RUNS = 'https://steamcommunity.com/sharedfiles/filedetails/?id=1632233159'
NEWS = 'https://store.steampowered.com/oldnews/?appgroupname=20XX&appids=322110&feed=steam_community_announcements'


def source(key, title, url, fact, limit, kind='firsthand'):
    return dict(id=f'TWENTYXX_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · 20XX 原作简中商店', STEAM,
           '游戏正式名为 20XX，2017 年 Steam Windows 本体有简体中文、单人、本地双人和随机重组关卡。',
           '使用 App 322110；不混入续作 30XX、Hawk、Draco 或非 PC 版本。', 'official_store'),
    source('CHAR', 'PC 实录 · 本体 Nina 和 Ace', 'https://www.youtube.com/watch?v=k2mFB6vXAuA',
           'PC 实录展示 Nina 和 Ace，各自在同一基础路线中有不同普通输入表现；Nina 从远一点的位置操作，Ace 的默认虚构动作更贴近画面对象。',
           '只比较本体两位角色、屏幕距离和输入感。'),
    source('PC', '2017 正式 PC 实录 · 基地和早期关卡', 'https://www.youtube.com/watch?v=6rSVYs994Do',
           '正式发行的 Windows 游戏实录展示进关、随机平台、关末选择和基地。',
           '不同开局的布局、掉落和出口可能不同，只问题面上已出现的内容。'),
    source('MODES', 'Steam · 原作规则和 Reverent', 'https://store.steampowered.com/app/322110/20XX/',
           '正常游玩失败后回 HQ；Reverent 有三条命。关卡随机重组，支持与朋友本地双人。',
           '本体离线规则；不要求联网或线上排名。', 'official_store'),
    source('ZONES', 'Steam 实录资料 · 四个区域和首领章节', GUIDE,
           '四种本体区域为 Agnisort（高温设施）、Frostor（冰原数据中心）、Skytemple（空中石庙）、Vaculab（丛林站）；普通流程关末能在本次展示的首领关之间选路。',
           '选项用区域视觉短名；出口是情境条件，不能假定每把都提供同样选择。'),
    source('SOUL', 'Steam 实录资料 · 基地 Soul Shop 与灵魂芯片', GUIDE,
           '基地可查询解锁项目；Soul Chips 带回基地，用于永久扩充后续随机物品池，也有部分只带进下一趟的已解锁项目。',
           '仅游戏内进度，不写真实支付，不把关内螺母当作永久资源。'),
    source('NUTS', 'Steam 实录资料 · 关内螺母和商店', GUIDE,
           '关内商店使用 Nuts，回基地不保留；能买本趟的强化，部分有补血装置。',
           '只问柜台已经出现或玩家亲眼看过的选项，不假定物品或补给固定。'),
    source('CORE', 'Steam 成就 · 匹配套装与不同 Core', ACHIEVEMENTS,
           '有四件匹配 Core 与四件不同 Core 的独立成就；混搭及套装都可实际穿戴。',
           '按已出现的部分和已解锁候选作答，不把成就当唯一玩法。', 'official_store'),
    source('BOOTS', 'Steam 实录资料 · Core 的脚部效果', RUNS,
           '脚部 Core 有悬停和二段跳等不同效果；装了某一部位仍可继续更换同部位。',
           '不写具体掉落率，不假定同时装备两种靴子。'),
    source('GLORY', '开发者原版 Steam 公告 · Glory Zone',
           'https://store.steampowered.com/news/posts/?appids=322110&enddate=1531532396&feed=steam_community_announcements',
           '原作沿途有可选择进入的 Glory Zone 挑战；部分主题强调速度或单独任务。',
           '只用已出现或玩过的挑战房；不假设每张图入口、要求或奖励相同。', 'developer'),
    source('REWARD', 'Steam 实录资料 · 关末能力和其他奖励', RUNS,
           '普通流程关底结算能够在首领能力、螺母或强化中做选择；选项以当前出现的奖励为准。',
           '不讲电子游戏外的攻击方法或介绍掉落优化。'),
    source('PROTOTYPE', 'Steam 成就与 PC 实录 · Very Safe Lab', RUNS,
           'Very Safe Lab 有 Prototype Augments；原型有副作用，玩家可以略过。',
           '只问看明说明、试用或离开，不假定所有原型数值或副作用相投。'),
    source('RUSH', 'Steam 成就和实录 · Rush Job', RUNS,
           '基地有 Rush Job 入口；原作 Rush Job 接连出现首领，可跳过常规长路线。',
           '模式名与成就可核对。只问本机或过去玩过的本体场景，不依赖实时排名。'),
    source('ENDLESS', 'Steam 成就 · Endless 和原版通关', ACHIEVEMENTS,
           '除了普通通关，原版 Endless 可继续通过更多关卡；成就记录第 16、25、40 关。',
           '只问已体验的无尽规则和结束一趟的选择，不写解锁捷径。', 'official_store'),
    source('OPTIONS', '开发者 Steam 原作更新 · Autocharge', NEWS,
           '原版 1.40 正式更新之后的公告含 Autocharge 修正；这是本体可用的自动蓄力设置。',
           '只让玩过这个设置的玩家比较，排除测试分支独有和附加人物。', 'developer'),
    source('TIMER', 'Steam PC 实录资料 · 计时选项', RUNS,
           '原作可以从选项打开计时显示，也有原作普通流程限时成绩。',
           '只问是否偏好屏幕上有计时，不引用纪录门槛及联网排名。'),
]


GROUPS = [
    ('从基地派谁出发', '比较本体两位角色的距离和屏幕节奏，以及双人分工意愿。', [
        ('换了 Ace 还是接着 Nina', '刚用 Nina 走过冰原。下一把回到基地，你接着用她，还是换 Ace？',
         [('继续用 Nina，想把刚摸熟的距离感用下去', 't'), ('换 Ace，看看靠近以后节奏差在哪', 'i')], 'CHAR ZONES PC'),
        ('同屏互换角色或原样再来', '上把同屏你用 Ace，搭档用 Nina。回到基地，你提议换角色，还是照上把接着玩？',
         [('提议换，想体验一把搭档刚才的玩法', 'r'), ('照原样，刚才的配合才熟起来', 'b')], 'CHAR MODES'),
        ('Ace 跳台失手再用他或换人', '用 Ace 连着两把掉在同一类跳台。再开一把，你想继续用他，还是换 Nina 找找感觉？',
         [('继续 Ace，想弄清哪一下老是没踩准', 't'), ('换 Nina，想先看看换人后还会不会卡', 'i')], 'CHAR STORE PC'),
    ]),
    ('这一关出去走哪边', '用当局实际给出的关门比较路线熟悉度及场景偏好。', [
        ('高温设施与空中石庙', '这次关末给了高温设施和空中石庙两个出口。你先走哪个？',
         [('走高温设施，想再试一遍认得的那类路面', 't'), ('进空中石庙，想看看这回浮台怎么排', 'i')], 'ZONES PC'),
        ('冰原与丛林', '冰原和丛林的门都亮了。上把冰原跳得不太顺，你想再进冰原，还是先去丛林？',
         [('去冰原，想再练练这类平台', 'f'), ('去丛林，想先看看这趟新排的路线', 'i')], 'ZONES PC'),
        ('双人出口让谁选', '双人打到下一关的分岔，你熟石庙，搭档想去冰原。下一关你们选哪个？',
         [('去石庙，我先领一段熟悉的路', 'y'), ('去冰原，这关让搭档选自己想去的', 'r')], 'ZONES MODES'),
    ]),
    ('给自己怎样的节奏', '以已体验的可选规则比较重来压力、操作节奏和读屏偏好。', [
        ('在三条命模式练或开正常流程', '连续两趟都提前回基地。下一趟你会开三条命的 Reverent，还是再跑普通模式？',
         [('开 Reverent，想多看几段后面的路', 'p'), ('跑普通，想再把开头那段按顺', 't')], 'MODES PC'),
        ('自动蓄力或自己掌握松手', '自动蓄力和手动蓄力都试过。用 Nina 再开一趟，你会留哪种？',
         [('留自动，想把注意力放在平台上', 'navigation_information_review'), ('留手动，喜欢自己掌握松开的那一下', 't')], 'OPTIONS CHAR'),
        ('让计时一直开着或先关掉', '这次想走到以前没到过的关。开局要不要把计时显示留着？',
         [('留着，回来可以对照几段用了多久', 'game_recording'), ('关掉，想走走停停地看每段路', 'p')], 'TIMER STORE'),
    ]),
    ('资源是这趟用还是留着', '分清基地芯片与关内螺母，比较当前体验与以后机会。', [
        ('带一趟还是永久加进物品池', '回基地只够选一样。芯片用来永久解锁新强化，还是带上一件熟悉的强化开下一把？',
         [('永久解锁，想以后在不同路线里碰见新东西', 'i'), ('带熟悉的开局，想先把下一把的目标走完', 'f')], 'SOUL'),
        ('柜台换强化或带螺母离开', '关内柜台有件想试的强化。现在换走，还是把螺母留给后面的商店？',
         [('现在换，正好有机会看看它有什么变化', 'i'), ('先带走螺母，等后面看到更合适的东西', 'p')], 'NUTS'),
        ('芯片到手查解锁或马上再开', '刚把一把攒的芯片带回基地。你先去查新解锁，还是直接进传送门？',
         [('去 Soul Shop，想确认哪些东西已经能遇到了', 'management_status_review'), ('直接再开，刚才的手感还在', 't')], 'SOUL PC'),
    ]),
    ('这扇挑战门进不进', '采用实际显示的可选挑战和普通路线，允许玩家留在主路。', [
        ('岔路亮了传送门', '主路边有个 Glory Zone 入口。你正顺着路走，会进去接个挑战，还是先跑这段主路？',
         [('进挑战门，想看这回房间要我做什么', 'i'), ('跑主路，想保持刚刚找到的节奏', 'f')], 'GLORY PC'),
        ('再试曾没拿奖励的挑战', '遇到以前没拿到奖励的限时房。你会再进去试，还是把这趟留给后面的新区域？',
         [('再试限时房，想看看这次能不能接顺', 't'), ('留给后面的区域，想知道没走过的段落长什么样', 'i')], 'GLORY ZONES'),
        ('搭档要打挑战房', '双人时搭档想进 Glory Zone，你只剩一点血。你们试这间房，还是先继续找补给？',
         [('一起进，我愿意配合搭档试这间房', 'r'), ('先走主路，想留到补给后再碰挑战', 'f')], 'GLORY MODES NUTS'),
    ]),
    ('身体上的装备怎么留', '用 Core 实际部位和套装变化比较试搭、收齐及操作偏好。', [
        ('换二段跳还是保留悬停', '脚上现在能悬停，面前是二段跳靴。你换上试试，还是接着用悬停？',
         [('换二段跳，看看以前绕过去的平台能不能接上', 'i'), ('留悬停，已经熟悉多出来的那点时间', 't')], 'BOOTS CORE'),
        ('第四件或留原部件', '同套 Core 已有三件，面前是第四件。你愿意凑齐，还是留现在已经顺手的那件？',
         [('装上第四件，想看看整套多了什么', 'f'), ('留混搭，现有那件是我真用得上的', 'p')], 'CORE BOOTS'),
        ('先试新头部或把螺母留下', '柜台有一件没戴过的头部 Core。你想买来试组合，还是留着螺母等自己更在意的部位？',
         [('试新头部，看看现有几件搭起来什么感觉', 'creative_edit_trial'), ('留螺母，想等自己更常用的那类部件', 'f')], 'CORE NUTS'),
    ]),
    ('新能力还是原来的组合', '用真实的可拒绝奖励和原型比较试新及保留游戏习惯。', [
        ('领首领能力或拿螺母', '首领房结束，这次能拿它的能力或一包螺母。你会选哪个？',
         [('拿能力，想带去下一种地图看看', 'i'), ('拿螺母，把下一次选择留给柜台', 'p')], 'REWARD PC'),
        ('继续专用原本的普通操作', '到第六关，你还只用最初那一招。面前又出现新能力，你是想试一试，还是保留这趟原来的玩法？',
         [('试新能力，想亲眼看看它是什么样', 'i'), ('不用，想把这趟按一开始的玩法走完', 'f')], 'REWARD PC'),
        ('走进挂着安全招牌的实验室', 'Very Safe Lab 拿得出带副作用的原型。你看完说明会带一个，还是空手回主路？',
         [('带走一个，想看这趟会因此变成什么样', 'creative_edit_trial'), ('空手走，我想保留已经打顺的那套', 't')], 'PROTOTYPE'),
    ]),
    ('下一把走多长的路', '比较亲自体验过的普通关、Rush Job 与无尽流程。', [
        ('回基地走长路线或进 Rush Job', '今天只想再开一趟。你选接连见首领的 Rush Job，还是从第一段平台开始跑？',
         [('选 Rush Job，想把几个首领的画面重新接起来', 't'), ('走普通路线，想看一路的布置怎么变', 'i')], 'RUSH MODES'),
        ('已经过十六关继续或收手', '无尽已经过了第十六关。接着看看装备还能长什么样，还是趁手感好先结束这一趟？',
         [('继续，想看看这套 Core 还能搭成什么', 'creative_edit_trial'), ('先结束，我有过这一趟就挺满足', 'pace_flexible')], 'ENDLESS CORE'),
        ('八关后还要不要开无尽', '普通路线终于走完。这次回基地你想开无尽，还是再开普通，给这趟定个想达成的小目标？',
         [('开无尽，想看长起来以后平台会怎么变', 'i'), ('再开普通，想用一趟去练以前失手的地方', 'f')], 'ENDLESS MODES'),
    ]),
    ('角色手感还记得什么', '回想本体角色距离和同屏配合怎样形成实际体验。', [
        ('拉开距离或就近一气呵成', '回忆 Nina 和 Ace 两条路线，你更怀念隔着平台操作，还是靠近后那几下连在一起？',
         [('隔着平台，喜欢先弄清屏幕上两边的位置', 'navigation_information_review'), ('靠近连起来，喜欢一气呵成的手感', 't')], 'CHAR PC'),
        ('本地两人谁挑的路', '同屏玩过几次。后来还记得的是谁先挑了关门，还是两人终于一起走过一段难跳的路？',
         [('挑门，记得对方当时为什么想去那个地方', 'r'), ('一起过平台，最记得两个人终于都跟上了', 'b')], 'ZONES MODES'),
        ('老角色或换角色的第一关', '如果要给朋友看最像你玩《20XX》的一小段，你会选惯用角色的一把，还是选第一次换人的那把？',
         [('惯用角色，愿意给人看那些磨顺的动作', 't'), ('第一次换人，愿意分享当时才看见的差别', 'i')], 'CHAR STORE'),
    ]),
    ('哪个地方最留得住印象', '用四种已证实主题和变动平台回顾美术记忆或空间经历。', [
        ('亮冰原和暖色设施', '不看名字，只凭画面，你更快想起冰原蓝白的背景，还是高温设施那片红光？',
         [('冰原，最记得画面让整段看着很冷', 'a'), ('高温设施，记得亮色里平台的位置特别醒目', 'navigation_information_review')], 'ZONES PC'),
        ('空中石庙楼层或丛林站枝叶', '空中石庙的高台和丛林站的绿背景，你更愿意停下来再看哪边？',
         [('石庙，想再看看几个高台之间怎么连起来', 'navigation_information_review'), ('丛林站，喜欢树叶和设施挤在一起的样子', 'a')], 'ZONES PC'),
        ('熟主题的新排法或记住那次跳过的路', '重开时还是那个熟区域，跳台却换了。你更记得看见新排法那一刻，还是某次终于走顺的路线？',
         [('新排法，最有意思的是没法照昨天的路走', 'i'), ('走顺那次，记得自己终于把几个落点连起来', 't')], 'STORE PC'),
    ]),
    ('一局结束还想留下什么', '从本体有效的解锁、通关和挑战结果回顾习惯。', [
        ('四件套或第一次走完', '第一次凑齐整套 Core 和第一次正常通关，你更想留下哪趟的记录？',
         [('凑齐 Core，那一趟开始时没想到最后能拼成一套', 'creative_edit_trial'), ('第一次通关，记得自己走了多少次才走到头', 'f')], 'CORE ENDLESS'),
        ('跳台过关还是发现装备说明', '回到基地以后，还想得起来的是最难跳的那段，还是某件解锁后跑法马上变了的装备？',
         [('最难跳的那段，记得自己最后在哪落脚', 't'), ('那件装备，记得读完说明后忍不住多试了一把', 'i')], 'PC SOUL BOOTS'),
        ('显示计时或无尽关数', '只留一个成绩给下次看，你会留普通流程的时间，还是无尽里走到的关数？',
         [('留时间，下次可以对照自己熟了多少', 'game_recording'), ('留关数，我更想记住那趟一直走到了哪', 'management_status_review')], 'TIMER ENDLESS'),
    ]),
    ('回想哪种意外最开心', '以可选挑战、局后选择和真正经历过的变化回顾动机。', [
        ('岔路挑战成功或一路平顺', '记忆里更开心的是岔进 Glory Zone 拿到了东西，还是那把一路不绕弯、走得特别顺？',
         [('岔进挑战，最喜欢临时改变路线有了收获', 'i'), ('一路走顺，最喜欢当时想做什么就都做成了', 'f')], 'GLORY PC'),
        ('原型副作用或基础组合', '最愿意讲给朋友的是带原型后变得手忙脚乱的局，还是只用老一套也走远的那局？',
         [('带原型的局，会讲它怎么把整趟都变了', 'creative_edit_trial'), ('老一套走远的局，会讲熟练以后到底能走多远', 't')], 'PROTOTYPE REWARD'),
        ('Rush Job 连着打或中途一起停下', '和朋友聊起玩过的两把，你更愿意回忆 Rush Job 一扇门接一扇门，还是普通双人局中途停下来一起选路？',
         [('Rush Job，记得整段反应都没有松过', 't'), ('普通双人，喜欢那一会儿商量走哪扇门', 'r')], 'RUSH ZONES MODES'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TWENTYXXPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'TWENTYXX_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只按本人玩过的 Steam Windows 20XX 正式本体情境作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='twentyxxpc', title='20XX', game_ids=['steam-322110'],
              scope='Steam Windows 原版 20XX。Nina、Ace、随机平台、关末出口、芯片与螺母、Core、挑战房和本地模式。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 中文商店正式名和英文相同，均是 20XX。商店列出简体中文，显示时可沿用游戏库的中文类型补充。',
                               '只用原版 20XX、原生 Windows 与已实装情境。排除 30XX、Hawk 和 Draco 附加人物及实时排行榜。',
                               '12 道专属问题和 4 道跨游戏题，最多补问 2 道。专属的每道题都可以依次换两次。'],
              modes=[dict(id='default', label='20XX · Steam PC 原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
