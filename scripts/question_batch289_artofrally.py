"""Original PC questions for the standalone art of rally and its free updates."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/550320/art_of_rally/?l=schinese'
FAQ = 'https://steamcommunity.com/app/550320/discussions/0/4340984986767838110/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'AOR_{key}', title=title, url=url, kind=kind, checked_at='2026-12-01',
                supports=[fact], limits=limit)


SOURCES = [
    source('STORE', 'Steam 简中产品页 · 本体与“拉力赛艺术”用名', STORE,
           'App 550320、简中界面，单人 PC；简中产品简介使用“拉力赛艺术”，澳大利亚另列付费。',
           '保留库内《艺术拉力》显示名，支持简中别名和原名。', 'official_store'),
    source('ZH', 'Steam 简中评价 · art of rally 的中文受众',
           'https://store.steampowered.com/app/550320/art_of_rally/?curator_clanid=36693366&curator_listid=57327&l=schinese',
           'Steam 单列简体中文评测，快照超过 50；中文有细致的本体生涯及各地场景讨论。',
           '只用于可读名和中文受众核对。', 'firsthand_gameplay'),
    source('FAQ', 'Funselektor 游戏常见问答 · 本体七地区与离线入口', FAQ,
           '本体含芬兰、撒丁岛、德国、挪威、日本、肯尼亚、印尼；各有自由漫游与分方向的计时，单人可玩生涯、自定义和计时。',
           '澳大利亚是 DLC；不以每日榜、每周榜、账号或联网多人为默认。'),
    source('HISTORY', 'Funselektor 官方产品页 · 历史组别、照片和回放',
           'https://www.artofrally.com/index.html',
           '职业时代由多级历史组别组织，有 Group B、Group S 和 Group A，附拍照和回放。',
           '按 FAQ 更新后本体的地点；旧页面的赛段总数不采用。', 'official_product'),
    source('HERITAGE', 'Funselektor 免费怀旧更新 · 本地幽灵、照片拍立得与原车',
           'https://store.steampowered.com/news/posts/?appids=550320&enddate=1606860106&feed=steam_community_announcements',
           '本地最快用时产生幽灵；游戏内照片显示为首页拍立得；Group 2 的 le gorde、la regina 等内置车。',
           '仅使用本地已有最快记录，不绑定下载他人记录。'),
    source('KENYA', 'Funselektor 免费肯尼亚更新 · Mara Simba、纳库鲁湖与卡鲁拉',
           'https://store.steampowered.com/news/posts/?appids=550320&enddate=1628729258&feed=steam_community_announcements',
           '已上线 Mara Simba 漫游区，新增 Mount Kenya、Karura、Lake Nakuru 等赛段；the gazelle 为 Group 4，the hyena 为 Group B。',
           '免费更新进入本体，计时和漫游选项以已解锁为前提。'),
    source('INDO', 'Funselektor 印尼免费更新上线',
           'https://store.steampowered.com/news/app/550320/view/3289339938332473256',
           '印尼地点已上线，FAQ 确认其属于现版本体。',
           '各方向和地区按实际解锁显示。'),
    source('COLLECT', 'Steam 实玩地图 · 字母、拍照点、磁带和 Dune 的车',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2226818918',
           '每处漫游有对应拍照点、磁带、RALLY 字母和 Dune 的厢式车实拍。',
           '采用本体各地实际已见对象，不使用澳大利亚资料片，也不保证新地区带 Steam 成就。', 'firsthand_gameplay'),
    source('SARD', '自由漫游实录 · San Pietro Island',
           'https://www.youtube.com/watch?v=Uep7nANb0OQ',
           '实录分段点出自由漫游区名、可看风景点、黄色和红色等磁带、字母及厢车。',
           '只看记录的游戏对象，不提示收集最优路线。', 'firsthand_gameplay'),
    source('STATS', '官方 Steam 成就 · 生涯组别和本体漫游',
           'https://steamcommunity.com/achievements/550320',
           '成就验证 Group B／S 赛季、Korkatti Lakes、San Pietro Island 漫游相关条件、赛后记录和阶段目标。',
           '回顾游戏内阶段，不要求玩家达成成就。', 'official_product'),
    source('CUSTOM', 'Steam 实玩 · 自定赛三段及天气配置',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2404595040',
           '创建 Custom Rally 时能选多赛段及每段天气；重玩各项游戏模式可验证。',
           '只提供游戏菜单选项，无现实驾驶技巧。', 'firsthand_gameplay'),
    source('RESULT', 'Funselektor PC 免费补丁 · 多段累计和赛后回放',
           'https://www.reddit.com/r/artofrally/comments/17whnb1/',
           'v1.5.0 免费更新后，多赛段结算包含 Total Time，修复本体回放、照片和本地幽灵显示。',
           '只使用赛后当前可用的回放，不假定可长期存档回放。'),
    source('PHOTO', 'Funselektor 开发说明及官方作品页 · 本体回放拍照',
           'https://steamcommunity.com/app/550320/discussions/0/2148721013128474056/',
           '开发者确认暂停页可用拍照、复看回放或在回放中拍照，正式版官网继续确认。',
           '以本体已打开的功能窗口为前提。'),
    source('REVISIT', 'PC 本体官方讨论区实玩 · 可重新开某个职业年份',
           'https://steamcommunity.com/app/550320/discussions/0/4753074843851756724/',
           '实玩回复确认可从职业年份选择中再次游玩已做过的年份。',
           '题面不要求重置全部生涯。', 'firsthand_gameplay'),
]


def scene(name, prompt, options, keys, limit):
    return name, prompt, options, keys.split(), limit


GROUPS = [
    ('晚一点要去哪一个地图', '在本体竞赛和漫游地点中选择当下想体验的内容。', [
        scene('芬兰湖区和撒丁岛', '芬兰的 Korkatti 湖区还差两个发现，撒丁岛刚能去。你这次先开哪张图？',
              [('回芬兰，把还没找到的两项理清', 'c'), ('先去撒丁岛，想看看新地图是什么样', 'w')],
              'FAQ SARD STATS', '本体自由漫游，撒丁岛已显示可进。'),
        scene('日本计时还是独自逛', '想再去日本。你会开一段计时，还是进同一地区的自由漫游？',
              [('开计时，今晚想给这个地方留一笔成绩', 'f'), ('开漫游，想四处看看而不盯时间', 'w')],
              'FAQ HISTORY', '是在该地区两个不同的本体模式间选择。'),
        scene('新开的印尼和肯尼亚', '印尼已经能选，肯尼亚的 Mara Simba 还没逛完。今晚的半小时给哪边？',
              [('印尼，想先看看免费更新换了什么景色', 'w'), ('Mara Simba，想把上次没逛的那片接着看', 'quest_progress_review')],
              'INDO KENYA FAQ', '两处都属于已更新的本体漫游，不用澳大利亚 DLC。'),
    ]),
    ('发现三个东西先找哪个', '用内置磁带、字母和风景点体验不同的漫游目标。', [
        scene('RALLY 只差一个 L', '在 Korkatti 湖区，你的 RALLY 字母只差一个 L，旁边又发现个拍照点。先去哪儿？',
              [('先找 L，想把这五个字母凑齐', 'c'), ('先去拍照点，到了眼前就想看看', 'a')],
              'COLLECT STATS', '两种本体自由漫游目标均已出现。'),
        scene('San Pietro 彩色磁带和车', '在撒丁岛的 San Pietro Island，你会先找没捡到的彩色磁带，还是找 Dune 的那辆车？',
              [('找磁带，想补上列表里空着的几卷', 'c'), ('找那辆车，想先弄清它在岛上什么地方', 'w')],
              'SARD COLLECT', '只提本体真实收集对象，不给路线。'),
        scene('肯尼亚自由区做一项就够', '在 Mara Simba 想玩一小会儿。你会去认几个新的拍照点，还是继续补刚凑到一半的字母？',
              [('看拍照点，想给这片地图找到好看的角度', 'a'), ('补字母，想看看集齐会开出什么', 'c')],
              'KENYA COLLECT FAQ', '只假设玩家已进入并见过本体的地图收集物。'),
    ]),
    ('生涯继续哪一个组别', '按已开放的历史组别和车型安排职业进展。', [
        scene('B 组赛季后看见 S 组', 'B 组这一季刚结束，S 组也能选。你想先开 S 组，还是回去再打一遍上一季？',
              [('开 S 组，想看看游戏里换年代和组别是什么感觉', 'w'), ('重打 B 组，想对照第一次跑成什么样', 't')],
              'HISTORY STATS REVISIT', '当前年份和 S 组均已实际解锁。'),
        scene('开 Group 2 时有两辆车', 'Group 2 的车库里有 le gorde 和 la regina。你会留在用过的那辆，还是换成另一辆打这一季？',
              [('留用过的，想看看自己和它能走到哪儿', 'r'), ('换辆没用过的，想先看这季开起来哪儿不同', 'compare_available_setup')],
              'HISTORY HERITAGE', '以当前组别已可用的两台虚构赛车为前提。'),
        scene('玩过的年份在列表里还亮着', '生涯刚解锁一个新年份。你会往下走，还是回去给已经玩过的年份换台车再来？',
              [('先开新年份，想看到生涯下一个阶段', 'g'), ('回旧年份换车，想知道差别出在哪儿', 'compare_available_setup')],
              'REVISIT HISTORY', '从本体年份选择进入已可选年份，不删除整个生涯。'),
    ]),
    ('自定拉力怎样放赛段', '比较自定义单人赛段、天气及赛事长度。', [
        scene('三段能分别设天气', '自定义拉力要排三段。你会给它们都用同一种天气，还是给其中一段换个天气？',
              [('都用一样的，想专心看三条地图的区别', 'compare_available_setup'), ('给一段换天气，想让整场多一点变化', 'i')],
              'FAQ CUSTOM', '只使用自定义赛实际可选的天气。'),
        scene('肯尼亚赛段要开哪一个', '自定义设置里，第一段能放 Karura 或纳库鲁湖。你会让哪条先开场？',
              [('放 Karura，先上我想多打一遍的那段', 't'), ('放纳库鲁湖，想拿自己较少跑的地点开场', 'w')],
              'KENYA FAQ CUSTOM', '两个名称为免费肯尼亚更新的本体可选路段。'),
        scene('单段还是几个地方连起来', '今晚只开一局。你会只放一段自定义拉力，还是放三段看看会得到什么总用时？',
              [('只放一段，今晚想快点看到一次结果', 'pace_flexible'), ('放三段，想看几段放在一起的成绩', 'y')],
              'CUSTOM RESULT FAQ', '累计用时为已更新的本体多段成绩页。'),
    ]),
    ('计时目标只由自己定', '用可离线计时、正向与反向和本地幽灵建立小目标。', [
        scene('有自己的最佳幽灵', '想重做挪威的一个计时赛段，自己上次的幽灵可选。你会让它显示，还是只看画面和计时？',
              [('显示，想看看和自己的最佳是在哪儿拉开的', 'f'), ('不显示，想先完整跑一次再看总时间', 'pace_flexible')],
              'FAQ HERITAGE', '用户已在相同赛段有可用本地最佳。'),
        scene('同一条赛段两个方向', '德国有条计时赛段你只玩过正向。会留在这头再试一遍，还是去玩反向？',
              [('再来一次正向，想把这边的成绩做得更稳', 't'), ('去试反向，想知道同一个地方换个顺序是什么样', 'w')],
              'FAQ HISTORY', '仅两种已在计时菜单开放的方向。'),
        scene('Mount Kenya 已经留下一笔成绩', 'Mount Kenya 刚记下你的首个本地时间。你会马上再试，还是换到另一个肯尼亚赛段留首个记录？',
              [('重试这条，结果还新鲜，想看看能差多少', 't'), ('换另一条，想让这片有几个自己的基准', 'c')],
              'KENYA FAQ HERITAGE', '只用本体个人记录，无共享排行榜要求。'),
    ]),
    ('先看回放还是接着开下一段', '基于实际赛后结算和观看入口作时间取舍。', [
        scene('只剩一段时先看哪行', '多段自定义赛还剩最后一段。结算里有刚跑完的时间和累计时间，你会先看哪块？',
              [('刚才那段，想看这一次单独做得怎么样', 'f'), ('累计，想知道到这里整组赛程是什么样', 'management_status_review')],
              'RESULT CUSTOM', '选用已有 Total Time 字段的免费更新版本。'),
        scene('日本终点截图和下一段同时可办', '日本的赛段刚结束。你会先打开回放找一帧樱花画面，还是直接进入下一段？',
              [('看回放，想把那段画面留一张照片', 'a'), ('进下一段，想先把这一场多段赛完成', 'stated_objective_progress')],
              'HISTORY PHOTO RESULT ZH', '只用尚可打开的赛后回放或下一赛段。'),
        scene('看完自身表现或换一张地图', '纳库鲁湖的本地计时已经结束。你想看刚才的回放，还是退出选另一个肯尼亚赛段？',
              [('看回放，想知道跑完后从外面看是什么样', 'f'), ('换赛段，我这次更想看看肯尼亚的几个地方', 'w')],
              'KENYA HISTORY PHOTO', '回放限当次完成后的入口，不假定可事后找回所有回放。'),
    ]),
    ('拍立得里最想留什么', '拍照和主菜单照片是真实的取景手段。', [
        scene('想把一辆老车放进首页照片', '自己喜欢的老车开到了湖边。开拍照模式后，你想让车占画面多一些，还是留更多湖面？',
              [('把车放大，这张就是想记它', 'r'), ('多留一点湖面，想把这片风景放进首页', 'a')],
              'HISTORY PHOTO HERITAGE', '用本体可见取景和菜单拍立得。'),
        scene('漫游拍照点看过一个', '在 San Pietro Island 看过一个拍照点。你会当场另拍一张，还是继续逛，等看到别的地方再拍？',
              [('现在就拍，眼前这个角度已经顺眼', 'a'), ('再往前逛，想看看还有没有没想到的角度', 'w')],
              'SARD HISTORY PHOTO', '区分发现地图拍照点与另开拍照模式。'),
        scene('首页拍立得刚换了一张', '新照片出现在首页拍立得里。你会去同一地区找另一张景，还是换个地区把首页的画面凑得不一样？',
              [('留同一地区，想给喜欢的地方多留几张', 'a'), ('换一个地区，让首页多一点地形变化', 'w')],
              'HERITAGE HISTORY FAQ', '已用游戏内相机拍过，画面显示为内置拍立得。'),
    ]),
    ('车组和地点怎样错开', '以本体虚构车型、同组和不同地段的菜单作选择。', [
        scene('肯尼亚免费车两台看着不一样', '选车页里，Group 4 的 the gazelle 和 B 组的 the hyena 都有。你会用哪台开一段？',
              [('选 the gazelle，这次想从 Group 4 玩起', 'r'), ('选 the hyena，想换个组别感觉一下', 'compare_available_setup')],
              'KENYA FAQ HISTORY', '计时或自定义中两个组别已可选。'),
        scene('同一辆车去同一地区或换地方', '刚用一辆喜欢的老车跑过芬兰。你会留芬兰重来一次，还是带同一辆去德国？',
              [('再来一次芬兰，想比较自己两次的记录', 't'), ('选德国，想让同一辆车去个不同的地方', 'w')],
              'FAQ HISTORY HERITAGE', '在本体实际可选的地图和赛车里做搭配。'),
        scene('下一个地点以前少见的组别能选', '现在想去挪威玩一段。你更想继续用熟悉的 B 组，还是在同一地点试一台刚解锁的 A 组车？',
              [('用熟悉的 B 组，想把注意力留给新赛段', 'r'), ('试 A 组，想知道换组后游戏手感有什么差别', 'compare_available_setup')],
              'FAQ HISTORY', '题设处于可选地点和组别均已打开的单人菜单。'),
    ]),
    ('风景是哪段记到现在', '回顾玩家实际在游戏各地区见过的风景与记录。', [
        scene('一张日本和一张挪威', '日本和挪威都拍过一张。你最想在首页再看到哪张？',
              [('日本那张，想到它就是那一片樱花', 'a'), ('挪威那张，我想起的总是车和四周很空的那幕', 'h')],
              'HISTORY FAQ HERITAGE ZH', '以本人实际拍到的本体照片为前提。'),
        scene('肯尼亚心里留下一个地点', '肯尼亚既打过计时，也逛过 Mara Simba。现在先想到某次成绩，还是一个漫游时去过的地方？',
              [('成绩，有一次看见数字变短特别有印象', 'f'), ('漫游的地方，想回到那儿再看一遍', 'w')],
              'KENYA FAQ', '两种本体玩法均已实际体验。'),
        scene('印尼刚解锁的时候', '印尼刚能进时，你更记得打开地图后的第一个画面，还是做完第一条计时看到结果那一刻？',
              [('最先看到的画面，一下就知道自己到了新地方', 'a'), ('第一条计时的结果，那个数字成了自己的起点', 'f')],
              'INDO FAQ', '回顾已经试过的本体印尼区域及计时。'),
    ]),
    ('最想回到哪次职业比赛', '用历史组别和真实生涯推进区分回忆。', [
        scene('B 到 S 的变化', '玩到 S 组之后，你还会想念用 B 组一步步打上来的过程，还是更想接着用 S 组玩没见过的年份？',
              [('想回 B 组，前几季是从不会慢慢玩出来的', 'g'), ('想接着用 S 组，还想看后半段给了什么', 'w')],
              'HISTORY STATS REVISIT', '本人实际接触两组；按现有年份入口回顾。'),
        scene('自己喜欢的车并非成绩最好', '有一台老车你很喜欢，另一台给你留下了最好成绩。现在开游戏更想回车库找哪辆？',
              [('找喜欢的老车，挑这台时才最像玩自己的存档', 'r'), ('找记录那台，想知道那次成绩还能不能回来', 't')],
              'HISTORY FAQ HERITAGE', '题设两台车都在本体实际用过。'),
        scene('多段总榜和单段有反差', '有次总用时不理想，但其中一段发挥很好。你现在更想重做整场，还是挑那一段再打？',
              [('重做整场，想知道能不能把几段的成绩接起来', 'y'), ('重打那一段，想看看那回的手感能不能回来', 't')],
              'RESULT CUSTOM FAQ', '只回顾已发生的多段个人玩法。'),
    ]),
    ('收集最有意思的收尾', '在确实存在的字母、相机点、磁带和发现类别之间回忆。', [
        scene('撒丁岛最后捡到一卷磁带', '撒丁岛收过一圈之后，你最记得找完磁带，还是路过那些拍照点？',
              [('找完磁带，开始想知道每种颜色到底在哪儿', 'c'), ('拍照点，有几个地方我之后还折回来过', 'a')],
              'SARD COLLECT', '本人确实玩过本体 San Pietro Island。'),
        scene('第一次凑齐 RALLY', '第一次凑齐 RALLY 字母后，你更想再留在原图补其他发现，还是去看新开的漫游点？',
              [('继续补原图，这里还有没被我发现的东西', 'c'), ('打开新地点，想先看字母解锁了哪里', 'w')],
              'COLLECT SARD FAQ', '以本人实际体验到的本体顺序解锁为前提。'),
        scene('一张本地照片在首页又闪过', '那张自己拍的照片又出现在首页。记得更深的是为找角度多逛的过程，还是拍出来的成片？',
              [('多逛的过程，原来停下找角度还能发现别的地方', 'w'), ('成片，这个地方就是想这么留在画面里', 'a')],
              'PHOTO HERITAGE HISTORY', '只回顾通过本体相机拍摄过的图。'),
    ]),
    ('同一段还会为什么重开', '从实际本地计时和自由游玩回忆继续尝试的动机。', [
        scene('幽灵曾把差距摆到眼前', '拿自己的本地幽灵比过几次后，你更记得什么时候追上了它，还是最后的计时变了多少？',
              [('刚追上的那一下，想知道结果会不会保持下去', 'f'), ('最后的计时，两个结果摆在一起更清楚', 'k')],
              'HERITAGE FAQ', '只以本人已有的本地记录为题设。'),
        scene('同名地图的两个方向', '已经在同一条赛段试过两个方向。最想再玩熟的一边，还是想让冷门的那边多留几笔成绩？',
              [('再玩熟的，想让那个方向的成绩好一点', 't'), ('多试另一边，想让两个方向给我的感觉更完整', 'compare_available_setup')],
              'FAQ HISTORY', '本体计时同一段确有两个方向。'),
        scene('一天玩过生涯和漫游', '那天既推进过职业档，也开去漫游过。现在问最值得再来半小时，是哪一段？',
              [('职业档，想再打一段看下一个组别', 'g'), ('漫游，想回照片里那块地方接着逛', 'h')],
              'FAQ HISTORY HERITAGE', '比较本人确实体验过的两种模式。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'AORPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, options, sources, limit = row
        offset = (number + index - 1) % len(options)
        ordered = options[offset:] + options[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'AOR_{code}' for code in sources], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='artofrallypc', title='艺术拉力', game_ids=['steam-550320'],
              scope='2020 PC 本体的单人生涯、自定义拉力、本地计时、自由漫游和拍照，含免费肯尼亚及印尼更新。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 本体英文品牌 art of rally，简中简介用“拉力赛艺术”，沿用库内名称《艺术拉力》。',
                               '只使用已装入本体的七个地区，不使用付费澳大利亚扩展、线上排行榜和外置模组。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='艺术拉力 · PC 本体', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
