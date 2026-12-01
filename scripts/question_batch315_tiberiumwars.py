from question_authoring import SIGNALS, pack


PREFIX = 'TW24790'
MANUAL = 'https://gamepedia.cursecdn.com/cnc_gamepedia_en/5/51/Command_and_Conquer_3_Tiberium_Wars_Manual.pdf?version=e3a413e2bebe68ced75463ebd8223e7f'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'EA Steam 本篇商品说明', 'https://store.steampowered.com/app/24790/?l=schinese', 'developer', '2007 原作 Windows、泰伯利亚背景、GDI、Nod、凯恩和真人过场。', '仅 App 24790。'),
    reference('BUILD', 'Steam Windows 公开构建 17447444', 'https://steamdb.info/app/24790/depots/', 'store_build_history', '2025-02-27 默认发布构建。', '采用当前公版，排除零售旧构建。'),
    reference('WORKSHOP', 'EA 2025-02-27 PC 创意工坊正式更新', 'https://www.ea.com/games/command-and-conquer/news/steam-workshop-support', 'developer', '本篇支持从 Steam 工坊读取地图，Worldbuilder 公开。', '只用选图和地图制作界面，不依赖具体外部作品。'),
    reference('UI', 'EA 本篇 PC 手册：侧栏、目标、情报库', f'{MANUAL}#page=7', 'developer', '目标、奖励目标、资源、电量和情报库面板。', '只问虚构菜单。'),
    reference('ECON', 'EA 本篇 PC 手册：泰伯利亚与电量', 'https://static.wikia.nocookie.net/cnc_gamepedia_en/images/7/77/TW_Kane_Manual.pdf/revision/latest#page=7', 'developer', '精炼厂、绿晶和高价蓝晶、电力、建筑停用。', '只引用普通本篇通用功能。'),
    reference('GAME', 'EA 本篇 PC 手册：战场地图、勋带和单人遭遇战', f'{MANUAL}#page=12', 'developer', '战区地图、重玩、难度、奖励目标勋带和情报勋带，自订单人遭遇战。', '不依据老官方线上服务。'),
    reference('GDI', 'Windows GDI 本篇全程实况', 'https://www.youtube.com/watch?v=75aW8wAJf_s', 'firsthand_gameplay', '北卡罗来纳荒地、亚历山大、科隆、萨拉热窝、伯尔尼、意大利红区。', '稳定情节和菜单，不按 1.09 收益数值。'),
    reference('NOD', 'Windows Nod 本篇全程实况', 'https://www.youtube.com/watch?v=_y230PX9_U0', 'firsthand_gameplay', '戈达德开篇、巴西黄区、萨拉热窝、悉尼与凯恩之塔。', '稳定情节和菜单，不按 1.09 收益数值。'),
    reference('SCRIN', 'Windows 思金人本篇四章实况', 'https://www.youtube.com/watch?v=4KF0ueiNClY', 'firsthand_gameplay', '伦敦、慕尼黑、克罗地亚、19 号门槛及各章情报。', '只用科幻情节和地图。'),
    reference('ARCHIVE', 'PC 游戏内情报库文字与分类', 'https://cnc.fandom.com/wiki/Intelligence_Database', 'firsthand_gameplay', '红黄蓝区条目、Nod 档案和首发故事分类。', '只用世界设定，和资料片档案分开。'),
    reference('DIARY', 'EA 本篇 GDI 制作人日记', 'https://www.gamespot.com/articles/command-and-conquer-3-tiberium-wars-designer-diary-1-the-story-behind-the-gdi-faction/1100-6155386/', 'developer', '蓝、黄、红区的景观差异与 GDI 的故事视角。', '背景用，非版本数值。'),
    reference('GUIDE', 'PC 正式版三篇实玩与解锁', 'https://www.gamespot.com/articles/command-and-conquer-3-tiberium-wars-walkthrough/1100-6168146/', 'firsthand_gameplay', '打完 GDI 和 Nod 才开思金人，最终章和任务。', '不引用军事流程。'),
    reference('CUT', '本篇过场录像和章节目录', 'https://cnc.fandom.com/wiki/Command_%26_Conquer_3%3A_Tiberium_Wars_cutscenes', 'firsthand_gameplay', '格兰杰、博伊尔、凯恩、基莲和阿杰在各章的真人过场。', '只用本篇已出现的角色和段落。'),
    reference('PRIMA', 'EA 授权 Prima 原版序章和科隆档案页', 'https://www.cnclabs.com/cnc3/files/misc/CNC3_Preview_CCGW.pdf', 'firsthand_gameplay', '北卡序章、科隆的目标页和可解锁档案。', '不用作战解法。'),
]


SLOTS = [
    ('蓝绿晶和资金表', '在本篇确切晶体与精炼的资源界面取舍。', [
        ('遭遇战有一片近的绿晶，也有较远的蓝晶。开精炼厂后，你先采哪一片？', 'ECON UI GAME',
         [('先采绿晶，想让第一笔资金早点进账', 'q'), ('先采蓝晶，想看看贵晶这一趟能多收多少', 'f')]),
        ('手里够再开一座精炼厂，也可以先添一辆采集车。两边都有空位，你想先补哪项？', 'ECON UI',
         [('先补精炼厂，想让两边晶田各自有地方交货', 'y'), ('先添车，想先把现有精炼厂用起来', 'q')]),
        ('绿晶快采完了，附近还有新晶田。你先把旧采集车调过去，还是等资金够了给新田配精炼厂？', 'ECON GAME',
         [('先调车，想让这一轮收入别断太久', 'q'), ('等精炼厂，想给新田单独留一条收钱路线', 'y')]),
    ]),
    ('基地侧栏哪一块先补', '通过电量、建造栏和视图核查资源偏好。', [
        ('电力表已经变红。你先加供电，还是先从侧栏停掉一个暂时不用的建筑？', 'ECON UI',
         [('先加电，想给后面的设施也留余量', 'y'), ('先停一个，想看看能不能立刻让电表回来', 'f')]),
        ('开一座新厂后，钱还在涨，电量余得不多。下一笔你先花在采集，还是给电网留余量？', 'ECON UI',
         [('先花在采集，想把水晶这条收入做大', 'g'), ('先补电，免得下一项想建时卡住', 'y')]),
        ('侧栏的建造已经排上，晶体收入却忽然慢了。你先看小地图上的晶田，还是先翻资金和电量表？', 'UI ECON',
         [('先看晶田，想弄清哪里采空了', 'p'), ('先看两张表，想确定是缺钱还是建设没跟上', 'y')]),
    ]),
    ('战役先看哪一路', '用本篇真正可选的战役菜单区别叙事动机。', [
        ('开战役时，GDI 和 Nod 都能选。你先跟格兰杰看蓝区，还是先听凯恩解释他的计划？', 'STORE GDI NOD DIARY',
         [('先去蓝区，想知道 GDI 怎么看这次灾变', 's'), ('先听凯恩，想从另一个立场看同一件事', 'r')]),
        ('两边都通关后，思金人亮了。你这次先看伦敦开头，还是回旧档补一关 Nod？', 'GUIDE SCRIN NOD',
         [('先去伦敦，想看看第三方是怎么进场的', 'w'), ('先补 Nod，上次还漏一条我想弄清的情报', 'c')]),
        ('GDI 的战区地图推进到欧洲，你想接着看北欧段落，还是回北卡序章补可读档案？', 'GAME GDI PRIMA',
         [('接着去北欧，我想知道故事下一步怎么走', 's'), ('回北卡，想补上开篇漏下的东西', 'c')]),
    ]),
    ('战区列表上的两种章法', '从三条线路与已完成章节挑真正可操作的重玩动作。', [
        ('打过了 GDI 和 Nod 的萨拉热窝。重放地图时，你先重看 GDI 的简报，还是 Nod 的那一段？', 'GDI NOD CUT GAME',
         [('重看 GDI，想看看格兰杰当时知道什么', 'p'), ('重看 Nod，想听这一边怎么解释那座城', 's')]),
        ('凯恩之塔看过了。两章都能选时，你去思金人的 19 号门槛，还是回悉尼补档案？', 'NOD SCRIN GUIDE GAME',
         [('先看门槛，想把关于塔的线索对到一起', 'p'), ('先回悉尼，还想多看看凯恩阵营这一路', 's')]),
        ('第一次通科隆时只拿到通关牌。回战区页，你要再试难一点，还是同难度补勋带？', 'GAME GDI PRIMA',
         [('上难度，想看看熟图换个条件还能不能过', 'k'), ('补勋带，想把现在漏的内容先收全', 'c')]),
    ]),
    ('情报库现在读还是以后读', '通过真实档案名称、进度和观看方式区分阅读习惯。', [
        ('情报库刚解锁红黄蓝区。你先读清这三块地的区别，还是先回战区地图看它们长什么样？', 'ARCHIVE DIARY GAME',
         [('先读，想理清人和泰伯利亚各在哪些地方', 'p'), ('先看图，想自己记住各区的颜色和样子', 'a')]),
        ('科隆弹出新情报，你已经能继续主线。现在就打开看，还是过关回档案里一起读？', 'PRIMA UI GDI',
         [('现在看，刚发生的事情还记得清楚', 's'), ('先过关，想把同一段的档案集中读完', 'q')]),
        ('战役选页只差情报勋带。你想回去找没解锁的档案，还是先翻已经收齐的 Nod 篇？', 'GAME UI ARCHIVE',
         [('找没解锁的，想让那关的档案也齐全', 'c'), ('先翻 Nod 篇，想把已经看过的故事顺一遍', 's')]),
    ]),
    ('离开主线换一张图', '使用已实装的遭遇战设置、官方地图和工坊。', [
        ('开本篇遭遇战时，能调起始资金。你留默认，还是加一点先试三派的基地栏？', 'GAME UI STORE',
         [('留默认，想练第一座精炼厂怎么把钱接上', 't'), ('多给些，想早点看到三派菜单有何不同', 'i')]),
        ('遭遇战设置里能关闭随机箱。你想留着增加变化，还是关掉只比同一起始条件？', 'GAME UI',
         [('留着，想给这张熟图添点偶然', 'i'), ('关掉，想弄清这次差别具体出在哪', 'f')]),
        ('官方图已经玩熟，工坊图也出现在单人列表。下一局你选熟图换阵营，还是留阵营换图？', 'WORKSHOP GAME BUILD',
         [('换阵营，想直接比较精炼和建筑栏', 't'), ('换地图，想看看别人画的红区是什么样', 'w')]),
    ]),
    ('工坊和自制景观', '在本篇更新可见的本地地图界面选择构图和测试。', [
        ('Worldbuilder 的红区地形才画了一半。你先铺蓝晶田，还是先把地表颜色和断层做出来？', 'WORKSHOP ECON DIARY',
         [('先放晶田，想让地图先有能玩的资源安排', 'y'), ('先做地表，想让人一进来就看得出是红区', 'a')]),
        ('工坊里一张图有漂亮的蓝区城市，另一张的水晶田配得很特别。你今晚先在单人列表试哪张？', 'WORKSHOP DIARY ECON',
         [('先试蓝区图，想看看别人怎么画出这座城', 'a'), ('先试水晶图，想看看新分布会怎么改变开局', 'i')]),
        ('自己做的图已经能打开了。你先固定原阵营测收支，还是切换三派逐个看界面？', 'WORKSHOP GAME STORE',
         [('固定一个，想用老习惯试清楚新图', 'f'), ('三派都试，想看看地图能长出几种开法', 'i')]),
    ]),
    ('读完简报先做哪件', '用章节、任务页和难度选择区分进度与理解。', [
        ('意大利红区的简报看完，还能打开额外目标页。你先把额外项读完，还是先按主目标往下做？', 'GDI UI GAME DIARY',
         [('先读额外项，想一次把这关的内容摸透', 'q'), ('先跟主目标，我想尽早知道这段的结果', 's')]),
        ('思金人的克罗地亚和 GDI 同地名。看到选页时，你先玩外星视角，还是回 GDI 那关对照？', 'GDI SCRIN GAME',
         [('先开思金人，想先看他们眼里的现场', 'w'), ('回 GDI，想把两边简报说的事对起来', 'p')]),
        ('悉尼打完后，任务记录说有附加内容没拿。你马上重开这章，还是接着去澳洲的下一站？', 'NOD GAME ARCHIVE',
         [('重开，想趁还记得剧情把这章补齐', 'c'), ('继续，最想先知道 Nod 到后面会去哪', 's')]),
    ]),
    ('最记得哪边的真人过场', '回顾本篇人物与叙事手法。', [
        ('打完 GDI 后，你想重看格兰杰和博伊尔的争执，还是听结局后的那段话？', 'GDI CUT GUIDE',
         [('重看分歧，想听清他们从什么时候开始说不到一起', 'p'), ('重看结局，更关心留下来的人怎么面对结果', 's')]),
        ('Nod 线看过凯恩和基莲。你更记得凯恩说起未来的神情，还是基莲有自己的判断时的样子？', 'NOD CUT',
         [('记得凯恩，他一出现整段故事的气氛就变了', 's'), ('记得基莲，那几段我会站她那边想一想', 'r')]),
        ('从亚历山大继续到萨拉热窝，你更记得简报里的角色，还是每个城市换过的地图色调？', 'GDI CUT DIARY',
         [('记得角色，事情是从他们怎么说串起来的', 's'), ('记得色调，地面景观一换就知道进了新段落', 'a')]),
    ]),
    ('三色分区怎么留在记忆里', '回顾泰伯利亚世界观、实景和档案。', [
        ('第一次看到意大利红区，你更记得满地晶体的画面，还是后来档案把三种区讲通的那一刻？', 'GDI DIARY ARCHIVE',
         [('记得画面，看一眼就知道这个地方和蓝区不同', 'a'), ('记得档案，读完才明白这是怎样的一颗地球', 'p')]),
        ('在 Nod 的巴西黄区一路看过来，你最想补黄区生活的档案，还是看同一年代蓝区的样子？', 'NOD DIARY ARCHIVE',
         [('补档案，想知道还有人怎样在黄区生活', 's'), ('看蓝区，想看看两块地图差得有多大', 'w')]),
        ('一局结束时再看蓝晶田，你更想记住那一片的颜色，还是两种晶体交货后的收入差？', 'ECON UI',
         [('记颜色，那片蓝晶在地图里格外显眼', 'a'), ('记收入，最有意思的是实收和我想的差多少', 'f')]),
    ]),
    ('换视角后才明白的事', '用三线重合的科幻地名回顾经验。', [
        ('第一次看思金人伦敦篇时，你最记得外星简报的口气，还是熟悉的城市从另一方看起来不同？', 'SCRIN GUIDE',
         [('记得简报，之前没想到他们会这样理解地球', 'r'), ('记得城市，一眼认得出又跟其他关的感觉不同', 'w')]),
        ('GDI 和思金人都去过慕尼黑。你想对一对两边的情报，还是看看同一座城怎么拍？', 'GDI SCRIN ARCHIVE',
         [('对情报，想补上双方各只说了一半的地方', 'p'), ('看画面，换过视角才注意到一些以前忽略的细节', 'a')]),
        ('都看过凯恩之塔和 19 号门槛后，你更记得塔本身的样子，还是三条故事在这里对上的感觉？', 'NOD SCRIN GDI',
         [('记得塔，这个东西一出现我就知道到最后了', 'a'), ('记得故事对上，原先没明白的地方终于连起来', 'p')]),
    ]),
    ('一盘下来最想留下什么', '回顾旧关的勋带、地图和自制反馈。', [
        ('有一关同时补满两条勋带。回想起来，你更喜欢档案终于齐了，还是任务页每个目标都亮了？', 'GAME UI',
         [('档案齐了，喜欢以后还能回来看这段', 'c'), ('目标都亮了，看到那一刻才觉得彻底打完', 'q')]),
        ('重开旧图一回后，你更记得弄清电量和晶田收支，还是换阵营后那套不一样的基地界面？', 'ECON GAME STORE',
         [('记得收支，一打开两张表就知道哪里还可以改', 'y'), ('记得新界面，原来的安排也要跟着变才有意思', 'i')]),
        ('试完自己画的地图，你最满意的是红区的色调，还是晶田摆得玩着顺手？', 'WORKSHOP DIARY ECON',
         [('满意色调，终于看着像自己想象的那片地方', 'a'), ('满意晶田，亲自玩过才知道布局好不好用', 'f')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()], 'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《命令与征服3：泰伯利亚战争》本篇的资源、地图、任务选页和剧情作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.command-and-conquer-3-tiberium-wars', '命令与征服3：泰伯利亚战争', ['steam-24790'],
    'Steam Windows 正式本篇和地图更新（public 17447444）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 24790，Windows 公开构建 17447444（2025-02-27）。',
           '仅 2007 本篇 GDI、Nod、思金人和更新后的地图选页。',
           '与凯恩之怒、早期泰伯利亚作品、旧版线上服务和用户模组区分。'),
)]
