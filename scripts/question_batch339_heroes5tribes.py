from question_authoring import SIGNALS, pack


PREFIX = 'H5T15370'
MANUAL = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/15370/manuals/H5X20047_PCS_MNL_guts.pdf?t=1692823670'
REFERENCE = 'https://www.bonddisc.com/ref/Heroes5-Manual-en-3-1.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', '育碧 Steam Windows 独立《东方部落》', 'https://store.steampowered.com/app/15370/Heroes_of_Might_Magic_V_Tribes_of_the_East/?l=schinese', 'developer', '独立资料片、三篇战役、兽人以及双升级。', '只用本作的正式单机。'),
    reference('BUILD', 'Steam Windows public 19081221', 'https://steamdb.info/app/15370/depots/', 'store_build_history', 'Windows 正式分支 19081221。', '原版 15170 另有构建。'),
    reference('UBI', '育碧《东方部落》产品资料', 'https://www.ubisoft.com/en-us/games/heroes-of-might-and-magic-v/dlcs/tribes-of-the-east', 'developer', '兽人与自由、系列剧情后篇、英雄成长。', '按 Steam 分发的独立可执行版本。'),
    reference('CN', '官方中文零售版名称在 PC 资料的记录', 'https://down.gamersky.com/pc/200806/14306.shtml', 'firsthand_gameplay', '中文零售名《英雄无敌V：东方部落》，记忆导师、大篷车和双升级用词。', '只作中文名称佐证，不取页面所述整合玩法或安装来源。'),
    reference('RULES', '育碧 Windows《东方部落》操作手册', MANUAL + '#page=15', 'developer', '记忆导师、宝物出售和组合套装、相同建筑的双升级。', '不取过期在线玩法。'),
    reference('TOWN', '育碧 PC 手册城镇和大篷车', 'https://www.mogelpower.de/manuals/HOMM5_Tribes_of_the_East_Englisch_Manual.pdf#page=13', 'developer', '城镇升级标记、价格说明、城镇间大篷车与到达。', '不采用现实运输策略。'),
    reference('MARKET', '育碧 PC 手册城镇面板', 'https://www.mogelpower.de/manuals/HOMM5_Tribes_of_the_East_Englisch_Manual.pdf#page=11', 'developer', '市场兑换资源、市政厅收入和资源仓库。', '仅游戏内经济。'),
    reference('TRIBES', 'PC 3.1 兽人角色手册', REFERENCE + '#page=62', 'firsthand_gameplay', '戈泰、库金、“纪念先祖”及终章重逢。', '仅兽人表现和剧情。'),
    reference('UNITS', 'PC 3.1 兽人双升级实录', REFERENCE + '#page=168', 'firsthand_gameplay', '地精陷阱师/巫医、半人马两支、天空/大地之女。', '不提供战斗组合。'),
    reference('STRONG', '东方部落据点建筑实录', 'https://mightandmagic.fandom.com/wiki/Stronghold_(H5)', 'firsthand_gameplay', '兽人据点、大地和天空之女的招募建筑、地图城镇。', '排除模组。'),
    reference('FATHERS', '原版 PC 实玩“一汗一族”', 'https://www.celestialheavens.com/717?layout=blog', 'firsthand_gameplay', '戈泰、库金、城镇、库金可到访记忆导师。', '只据实见角色、路标和档案。'),
    reference('SKY', 'PC 3.1 兽人篇天空之父实机', 'https://www.youtube.com/watch?v=9u-w8NgCBB4', 'firsthand_gameplay', '天空之父之怒、记忆导师、章节地图和角色。', '不用视频的战斗段落。'),
    reference('ASHA', 'PC 原生亚莎篇首章实玩', 'https://www.celestialheavens.com/711', 'firsthand_gameplay', '奥妮拉、乔瓦尼、黑暗能量按周补充及其选择菜单。', '只用剧情、魔法数字和城镇组织。'),
    reference('ARANTIR', 'PC 原生亚莎篇阿兰蒂尔实玩', 'https://www.celestialheavens.com/712', 'firsthand_gameplay', '阿兰蒂尔接过视角、记忆导师、资源、套装在该篇延续。', '只采用菜单及主线顺序。'),
    reference('PLOT', 'PC 三篇及序章全实录', 'https://www.youtube.com/watch?v=w7f7pSla-QM', 'firsthand_gameplay', '序章、亚莎线、先祖线、泽希尔线、三篇之间的剧情关联。', '不把其他资料片放进题面。'),
    reference('ZEHIR', 'PC 原生诸线和泽希尔终章实玩笔记', 'https://gamefaqs.gamespot.com/pc/938947-heroes-of-might-and-magic-v-tribes-of-the-east/faqs/74637', 'firsthand_gameplay', '终章泽希尔、返回的盟友与分线剧情、库金保留技能的机会。', '排除任何战斗流程。'),
    reference('PATCH', '育碧 3.1 正式补丁原始说明镜像', 'https://www.worthplaying.com/article/2008/8/19/news/54035-heroes-of-might-magic-v-tribes-of-the-east-v31-patch-available-now/', 'developer', '3.1 修正大篷车购买和双升级，保留单人地图和编辑内容。', '不引用过期联机功能或下载步骤。'),
]


SLOTS = [
    ('独立篇先从哪看起', '依次用真正的独立战役、节奏和新增兽人单人图开启。', [
        ('第一次开兽人序章，你先把教程提示看完，还是在能自由动以后先熟悉城镇面板？', 'STEAM UBI PLOT MARKET',
         [('先看教程，想知道兽人为什么会在这里', 's'), ('先看城镇，发现有几栏以前没用过', 'i')]),
        ('想试兽人据点。你跟戈泰走“纪念先祖”，还是开一张可以选择兽人的单人地图自己建城？', 'TRIBES UBI STEAM PATCH',
         [('跟戈泰，想知道几个部落是怎么聚到一起的', 's'), ('开单人图，城想照自己的顺序建', 'b')]),
        ('三个故事都打完后，还想回来玩一小会儿。你重进短序章，还是从泽希尔终篇挑一张熟悉的图？', 'PLOT STEAM ZEHIR',
         [('回序章，短短一关正好能走完', 'f'), ('回泽希尔篇，有个熟悉的地方想再逛一下', 't')]),
    ]),
    ('双升级的这一批怎么选', '用兽人两种实际升级菜单、重训和同城混用做取舍。', [
        ('据点开了地精的双升级。你把这批都升成地精巫医，还是留一部分做地精陷阱师？', 'RULES UNITS STRONG',
         [('都升巫医，想先把这一种看明白', 'q'), ('分成两种，想同一档看看它们有什么不同', 'i')]),
        ('统共就这点金币。半人马已经升了一支，你现在回城换另一支，还是留钱先按现有的继续？', 'RULES TOWN UNITS',
         [('回城重训，想实地看看另一支长什么样', 'i'), ('留钱，熟悉的这支还想继续试试', 'y')]),
        ('同一座骨屋能招天空之女和大地之女。你先各招一队看看，还是先招自己最想留的一支？', 'UNITS STRONG RULES',
         [('各招一队，想在同一张面板上对照', 'p'), ('先只招一支，想让自己的据点有一个固定风格', 'b')]),
    ]),
    ('据点今天的钱先花在哪', '用正式据点、城镇资源与升级图标的独立短情境。', [
        ('据点只够做一栋。你先升市政厅增加每天收入，还是先造那座能开的新招募建筑？', 'MARKET STRONG UBI',
         [('升市政厅，后几天还有几栋楼要准备', 'g'), ('造招募建筑，想先把新的选择打开', 'i')]),
        ('仓里的水晶有富余，只差点木材就能动工。你在市场换，还是等下一轮产出？', 'MARKET TOWN STEAM',
         [('现在换，等着修的这栋想赶快开工', 'f'), ('再等一轮，水晶想留给另外一项', 'y')]),
        ('双升级按钮亮不了，另一座城却还能造市场。你等资源给原来的升级，还是先给另一城添市场？', 'TOWN MARKET RULES',
         [('等升级，原先已经想到要招哪一支', 't'), ('先造市场，手头几种材料之后还要换', 'g')]),
    ]),
    ('记忆导师这趟去不去', '区别库金、戈泰和阿兰蒂尔的不同重分点时机。', [
        ('“一汗一族”里库金附近有记忆导师。你花金币换掉一项很少用的能力，还是留下金币修城？', 'RULES FATHERS TRIBES',
         [('换技能，想让库金后面用起来更顺手', 'i'), ('留修城钱，眼下有一栋楼已经等了几天', 'g')]),
        ('在亚莎篇遇到导师时，阿兰蒂尔有一项旧技能能调整。你现在改，还是等练出下一项再决定？', 'RULES ARANTIR ASHA',
         [('现在改，几次走下来已经知道哪里不合手', 'f'), ('再练一项，我想看清手上到底能拿到什么', 'y')]),
        ('戈泰这关找到记忆导师。你重新整理一整条技能，还是只换掉最用不到的那一项？', 'RULES SKY TRIBES',
         [('重整一条，想用这次机会换一种玩法', 'b'), ('只换一项，剩下的都用习惯了', 't')]),
    ]),
    ('大篷车什么时候开出去', '使用本体路线、在途时间和当前招募菜单。', [
        ('本城刚开了双升级，外城也有可招募的一批。你先在本城买，还是下个大篷车订单等它过来？', 'TOWN RULES PATCH',
         [('先在本城买，想今天就把这里能招的配好', 'f'), ('下车队订单，另一座城的那批我更想留', 'p')]),
        ('外城大篷车已经在路上。你留英雄等它到，还是让英雄先去地图上拾一趟资源？', 'TOWN MARKET',
         [('等到货，这一批是为了他特地订的', 't'), ('先去拾资源，车没进城也能先办完另一件事', 'w')]),
        ('周初招募栏刚刷新，能在同一个城下单几种来源。你一次把手头想要的订好，还是先买一种看何时到？', 'TOWN PATCH RULES',
         [('一起订好，省得下回合重新对各座城', 'r'), ('先订一种，想看这条路走一次多久', 'i')]),
    ]),
    ('亚莎篇这周怎么分资源', '基于实际黑暗能量条和二人章节成长来做选择。', [
        ('亚莎篇这周的黑暗能量快用完了。你现在就把剩下的用掉，还是留给下一个想收的种类？', 'ASHA ARANTIR RULES',
         [('现在用，眼前这批正好是想留下的', 'f'), ('先留，想把这周最后一点留给别的种类', 'y')]),
        ('亚莎篇换成阿兰蒂尔视角时，他刚起步。你先走向地图上能捡的资源，还是回城看已有的东西能建什么？', 'ARANTIR MARKET',
         [('先捡资源，想看看他开场能去哪儿', 'w'), ('先看城，想弄清现有的金子和材料够做哪项', 'q')]),
        ('周一的黑暗能量刷满了。你先翻阿兰蒂尔那边新开的选项，还是先让伴随的亡灵英雄用同一份额度？', 'ASHA ARANTIR ZEHIR',
         [('先看阿兰蒂尔，想把老主角这边安排好', 't'), ('分给陪他的人，也想养起另一位英雄', 'o')]),
    ]),
    ('背包里留下哪件宝物', '使用地图套装、宝物可交易和跨章记录。', [
        ('背包有两件龙系套装，另有一件单件属性更好。你先把套装穿上看合成效果，还是保留单件？', 'RULES ARANTIR',
         [('试套装，两件一起点亮是什么样我想看看', 'c'), ('留单件，眼下这个属性比别的更合意', 'q')]),
        ('市场里能卖宝物。你卖一件一直没戴的换金币，还是留着等再凑到同类套装？', 'RULES MARKET',
         [('卖掉，有栋建筑还差这点金币', 'f'), ('留着，要是拼成一套就还能派上用场', 'y')]),
        ('亚莎篇临近换章，你发现一件能带去下一章的套装部件。你绕路捡起来，还是先收掉这张地图的目标？', 'ARANTIR RULES PLOT',
         [('去拾部件，下张图还想用这套东西', 'c'), ('先结束章节，比较想看下段是谁接手', 's')]),
    ]),
    ('故事走到这里先看谁', '聚焦库金、戈泰、泽希尔三条真正的剧情节点。', [
        ('“纪念先祖”到了库金出门联系部落那一段。你先找她附近的地点标记，还是先翻戈泰交给她的任务？', 'PLOT TRIBES FATHERS',
         [('先逛附近，她从没来过的地方我也想看看', 'w'), ('翻任务，想知道戈泰究竟请她去找谁', 's')]),
        ('重玩戈泰拜访先祖之墓那关。你先找对话提到的地点，还是把附近上次没逛的地块也看一遍？', 'TRIBES PLOT ZEHIR',
         [('先找提示里的地方，我想知道跟先祖有何关系', 's'), ('先把旁边看完，这张地图有几处上次没去', 'w')]),
        ('到泽希尔终篇，几路熟人都要来帮忙。你先把眼前的新目标看完，还是先回顾库金等旧角色是怎么来的？', 'ZEHIR TRIBES PLOT',
         [('看眼前目标，想趁着记忆接上这一段', 'q'), ('先回顾旧人物，想理清他们为什么又走到一起', 'o')]),
    ]),
    ('先祖篇留下什么', '回顾两位兽人角色、地图和据点双升级。', [
        ('想起“纪念先祖”，你先想起戈泰回到先祖故事那段，还是库金去联系各部落的旅程？', 'TRIBES FATHERS PLOT',
         [('想到戈泰，他怎么理解先祖让我印象深', 's'), ('想到库金，想起她一个人去过好几个地方', 'o')]),
        ('“天空之父之怒”那张图，你最想回看去导师前的一段路，还是结束时故事给库金的新任务？', 'SKY TRIBES PLOT',
         [('回看找导师那一路，曾有几个地方总绕错', 'w'), ('看新任务，很想记起从这一步之后要去哪', 's')]),
        ('第一次开据点双升级时，你更记得骨屋的一对头像，还是第一次把两套升级都放进同一座城？', 'RULES UNITS STRONG',
         [('记得头像，刚看到它们时想给两支都试一遍', 'w'), ('记得城镇列表，终于像自己选出来的组合', 'b')]),
    ]),
    ('亚莎篇哪一幕难忘', '回顾奥妮拉、阿兰蒂尔、黑暗能量三个不同体验。', [
        ('亚莎篇开头，你更记得跟着乔瓦尼走的奥妮拉，还是地图上第一次出现自己的亡灵城？', 'ASHA PLOT',
         [('记得奥妮拉，从她看出去整段故事不一样', 's'), ('记得亡灵城，第一次点开很想看看里面能建什么', 'b')]),
        ('想起亚莎篇换成阿兰蒂尔那段，你最记得他上场时的新人物面板，还是和奥妮拉后来重新交在一起的故事？', 'ARANTIR ZEHIR PLOT',
         [('记得面板，开场那几项技能很快就认得', 'p'), ('记得两人的戏，想起他们各走一段后又碰上', 'o')]),
        ('第一次把黑暗能量用完时，你更记得等到新的一周，还是回想到底拿了哪些亡灵？', 'ASHA RULES',
         [('记得等周一，后来看到日期会想起要补额度', 'y'), ('记得收下的几批，当时挑了好一阵', 'c')]),
    ]),
    ('城镇里的哪一项还想留', '回顾车队、套装和资源建设三个可核的游戏结果。', [
        ('第一次让大篷车从另一城赶到，你更记得它在大地图上慢慢走，还是它实际到城后的招募结果？', 'TOWN PATCH',
         [('记得在路上，第一次发现这个图标真会动', 'w'), ('记得到城，原来隔座城也能这样买到', 'g')]),
        ('套装效果第一次亮起时，你更记得最后那件在哪找到，还是穿齐后面板多出的那项效果？', 'RULES ARANTIR',
         [('记得拾到的位置，绕了几次才回去拿', 'w'), ('记得面板，点亮时才感觉整套凑好了', 'c')]),
        ('兽人据点修了很久之后，你最想留市政厅成形的城景，还是最后整理过的招募页？', 'STRONG MARKET TOWN',
         [('留城景，建了很久才把那个地方变成那样', 'b'), ('留招募页，哪一层开过什么我都想记住', 'c')]),
    ]),
    ('通关后哪部分想再看', '围绕联结各篇角色、技能重配和独立地图记录。', [
        ('泽希尔的故事收尾后，你最想重看他召集各方的段落，还是看库金和戈泰再出现的那段？', 'ZEHIR TRIBES PLOT',
         [('看泽希尔，之前几条线在他这里合起来了', 's'), ('看库金和戈泰，没想到他们还能以那种方式回来', 'o')]),
        ('用过记忆导师之后，你更想保存第一次没改的旧档，还是想再开一遍走那条刚试过的技能线？', 'RULES FATHERS ARANTIR',
         [('留旧档，不想忘记最开始是怎么养出来的', 't'), ('重玩新线，刚开始顺手还想再用一次', 'i')]),
        ('“东方部落”里打过兽人单人图后，你回看时更容易认出地表的据点，还是新英雄头像？', 'STEAM STRONG TRIBES',
         [('认得据点，那个城在地图上远看也有印象', 'w'), ('认得英雄，常带他的那几关都能想起来', 'o')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《英雄无敌5：东方部落》独立篇的单人体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.heroes-v-tribes-of-the-east', '英雄无敌5：东方部落', ['steam-15370'],
    'Steam Windows 独立资料片（public 19081221，3.1 规则）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 15370 为独立《东方部落》。中文名称参照正式 PC 中文零售名称，Steam 版本语言以其商店数据为准。',
           '从三篇战役、序章、兽人据点、双升级、导师、套装和大篷车取题。',
           '不要求 Steam 15170 原版、其他资料片或整合模组。'),
)]
