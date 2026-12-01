from question_authoring import SIGNALS, pack


PREFIX = 'MNB22100'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Steam 初代 Mount & Blade 官方商品', 'https://store.steampowered.com/app/22100/?l=schinese', 'developer', 'Windows 单人、卡拉迪亚、可自选职业和自由游历。', 'App 22100，区分战团与霸主。'),
    reference('TW', 'TaleWorlds 初代下载和手册', 'https://www.taleworlds.com/en/games/mountandblade', 'developer', '初代当前官方稳定版 1.011。', '仅初代 Native 单人模块。'),
    reference('BUILD', 'Steam 初代 public 构建档案', 'https://steamdb.info/app/22100/depots/', 'store_build_history', '当前初代公开分支的构建 1326955。', '窗口以 Steam 的 Windows 公开分支为准。'),
    reference('MAN', 'TaleWorlds 初代 PC 手册', 'https://steamcdn-a.akamaihd.net/steam/apps/22100/manuals/manual_english.pdf', 'developer', '五个王国、背景和捏脸、存档政策、交易两侧与还原、队伍配置、关系、大地图、营地读书和退隐。', '限第 3、4、7、9、10 章非作战界面。'),
    reference('ORIGIN', '初代角色背景实玩表', 'https://mountandblade.fandom.com/wiki/Character_creation_(classic)', 'firsthand_gameplay', '商贩开局的货物、学生的随机书、外出动机和初始配点。', '使用 Classic 主表，排除早期版数值和战团。'),
    reference('TOWNS', '初代实际城镇酒馆和市集的入口', 'https://draketungsten.org/arcade/pcmanuals/mountandblade/Towns.html', 'firsthand_gameplay', '城内散步找商人、公会首领、酒馆英雄和旅行者、书商与竞技场主持。', '只取 Native 正式版仍存在的服务。'),
    reference('TRADE', '初代各城特产实玩表', 'https://draketungsten.org/arcade/pcmanuals/mountandblade/Trade.html', 'firsthand_gameplay', '苏诺的油、杰尔喀拉天鹅绒、帕拉汶麦酒、萨哥斯亚麻布和德赫瑞姆工具。', '只用产地信息，库存和售价按当局画面。'),
    reference('ZHMARKET', '原版 1.011 中文实玩地名', 'https://www.gamersky.com/handbook/201010/165561.shtml?tag=wap', 'firsthand_gameplay', '本体玩家称杰尔喀拉的商品为天鹅绒；原版地名和玩家自述。', '仅提取中文名和商品名，不使用玩家的作战或固定收益内容。'),
    reference('QUESTS', '初代专页的村长和公会首领委托', 'https://mountandblade.fandom.com/wiki/Quests_(classic)', 'firsthand_gameplay', '村长小麦或牛、公会首领交付酒货以及任务记录。', '仅初代明确列出的非暴力委托。'),
    reference('COMP', '初代 NPC 同伴记录', 'https://draketungsten.org/arcade/pcmanuals/mountandblade/Companions.html', 'firsthand_gameplay', '马尼德、雅米拉、凯特琳等原版同伴，含同伴在队内的相处反应。', '只使用初代已证实的角色、对话和队伍配置。'),
    reference('BOOK', '初代书籍、阅读进度和库存书', 'https://draketungsten.org/arcade/pcmanuals/mountandblade/Books.html', 'firsthand_gameplay', '书商、智慧门槛、营地选书、阅读进度及携带型工具书。', '只问游戏读书和库存。'),
    reference('CLAIM', '初代王位主张故事和酒馆线索', 'https://draketungsten.org/arcade/pcmanuals/mountandblade/Rebelling.html', 'firsthand_gameplay', '艾索娜、瓦尔丁、达斯塔姆、莱斯文和卡斯托；旅行者提供人物所在城镇。', '限虚构角色对话与是否接任务。'),
    reference('ZHCLAIM', '骑砍中文站初代人物译名', 'https://bbs.mountblade.com.cn/thread-2080816-1-1.html', 'firsthand_gameplay', '原版 1.011 的苏诺艾索娜夫人、哈劳斯、达斯塔姆译名。', '只取 1.011 角色译名，不引用自编时间线或模组事件。'),
    reference('TOUR', '初代竞技大会的主持人和奖项', 'https://strategywiki.org/wiki/Mount%26Blade/Tournaments', 'firsthand_gameplay', '向竞技场主持人询问开赛地点、赛后显示结算和奖励。', '仅菜单、旅行目标和奖励回顾。'),
]


SLOTS = [
    ('新角色怎么起步', '从真实出身、动机和捏脸中看玩家先投入什么。', [
        ('新档的成年经历可以选商贩或学生。你想带着货物开张，还是带一本书上路？', 'ORIGIN MAN TW',
         [('选商贩，出了门就去看市集的价', 'y'), ('选学生，想拿到书看看能学什么', 'g')]),
        ('角色出门的理由可以是想四处走走，也可以是失去亲人。你给这个新角色选哪段来历？', 'ORIGIN',
         [('选出去看看，我想边玩边决定去哪', 'w'), ('选失去亲人，想让这个角色有段牵挂', 's')]),
        ('第一张脸已经能用了。你进卡拉迪亚前还会继续捏一会儿，还是直接用这张脸？', 'MAN STEAM',
         [('再调一会儿，想给他留个一眼能认出的样子', 'a'), ('先用这张脸，我想赶紧上路', 'w')]),
    ]),
    ('进城先去哪里', '比较从城镇菜单直奔目标、沿街认识人和查看赛事。', [
        ('第一次到帕拉汶，要补食物。你从菜单直去市集，还是先在街上走到货商那儿？', 'TOWNS MAN TRADE',
         [('直进市集，粮买好就能走', 'q'), ('从街上走，顺路认认城里的位置', 'w')]),
        ('到萨哥斯后，你想买亚麻布，也想去酒馆看看有谁。先去哪儿？', 'TOWNS TRADE',
         [('先进市集，趁记得别处的报价先看货', 'y'), ('先进酒馆，看看有没有新面孔', 'o')]),
        ('进了城，市集和竞技场都能去。你先问主持人最近哪儿有大会，还是先买完要带的东西？', 'TOWNS TOUR MAN',
         [('先问大会，看看下一站值不值得改', 'w'), ('先买货，今天把原来的路走完', 'q')]),
    ]),
    ('市集这笔单怎么下', '用已确认的原版商品和实际交易菜单看取舍。', [
        ('苏诺的货商有油。包里还能放几样，你多进一点，还是留些格子给路上的东西？', 'TRADE MAN',
         [('多买几壶，想跑一趟像样的买卖', 'y'), ('留些格子，等逛到下个城再决定', 'w')]),
        ('在杰尔喀拉买天鹅绒时，看到要付的钱比预想多。你退掉几匹，还是照单拿下？', 'TRADE MAN ZHMARKET',
         [('退一部分，先留住做下一单的钱', 'y'), ('照单买，想试试这批货最后能卖出多少', 'f')]),
        ('到了德赫瑞姆，货商摆着工具。你现在补工具，还是等包里的旧货卖掉再说？', 'TRADE MAN',
         [('顺手买工具，到了产地就想带点东西走', 'c'), ('先清旧货，做完手里的这一趟', 'q')]),
    ]),
    ('村民和公会的活先接哪件', '用不同的初代民事委托比较人情、承诺与自由安排。', [
        ('村长在找小麦，你包里有几袋，原本准备卖掉。你留下给村里，还是照原计划进城？', 'QUESTS MAN',
         [('把麦子留给村里，眼前这件事就能帮上忙', 'o'), ('照原计划卖货，我想先做成这笔买卖', 'y')]),
        ('村长请你送几头牛过来。你眼下还有一趟买卖要跑，会先接村里的活吗？', 'QUESTS MAN',
         [('接下来，想把这个村的忙帮完', 'q'), ('先不接，手里的行程想由自己定', 'w')]),
        ('公会首领让你把一批酒送去另一座城的酒馆。它跟你原来想去的地方不顺路。怎么办？', 'QUESTS TOWNS',
         [('改行程接单，这趟至少有个明确的目的地', 'q'), ('照原路线逛，想看看原计划那边有什么', 'w')]),
    ]),
    ('组起自己的队伍', '用同伴招募、加点与食物栏比较人物和队伍经营偏好。', [
        ('在酒馆碰到马尼德，聊过后可以请他同行。你让他上队，还是先自己逛一阵？', 'TOWNS COMP MAN',
         [('请他来，想路上多听听这个人的事', 'o'), ('先独行，这阵子想自己决定每站去哪', 'w')]),
        ('雅米拉升级了。你先帮她补队伍欠缺的技能，还是继续加她手头已擅长的一项？', 'COMP MAN',
         [('补队里的缺口，希望几个人能各管一件事', 'y'), ('加原来的，想把她自己的长处养出来', 'g')]),
        ('队里还有主食，钱也够在村里再买别的吃的。你给队伍换换口味，还是留钱等发薪？', 'MAN QUESTS',
         [('添另一种食物，想让士气好看些', 'h'), ('把钱留着，我习惯先留足这周的工资', 'y')]),
    ]),
    ('书怎么读，点怎么加', '使用初代营地书籍与角色面板，比较试验和持续培养。', [
        ('酒馆书商有本现在就能读的书，也有本智慧还差一点的。你买哪本？', 'BOOK TOWNS MAN',
         [('买能读的，今天驻扎时就能开始看', 'q'), ('拿那本有门槛的，下次加点想给它留位置', 'g')]),
        ('营地已经读了半本书，包里还有另一本也能读。你读完手上这本，还是切过去看看进度怎么走？', 'BOOK MAN',
         [('把这本读完，我想先看到它带来的变化', 'q'), ('切到另一本，想试试两份进度怎么留', 'f')]),
        ('升级有一点技能点。你给自己加物品管理，多腾些格子，还是加交易，让整支队伍的买卖好做些？', 'MAN',
         [('加物品管理，下次收货不用老腾格子', 'c'), ('加交易，想让跑商这一套更顺', 'y')]),
    ]),
    ('遇见要你站队的人', '只问五国框架中的故事对话和是否承担名义身份。', [
        ('艾索娜夫人说完自己为何有权继位。声望够了，你先去问哈劳斯，还是答应帮她？', 'CLAIM MAN ZHCLAIM',
         [('问哈劳斯，想听清两人的说法差在哪', 'p'), ('答应她，我想知道这条故事怎么走', 's')]),
        ('酒馆里的旅行者知道达斯塔姆可汗在哪。你付钱问他，还是照原计划继续赶路？', 'CLAIM TOWNS STEAM ZHCLAIM',
         [('问达斯塔姆，想听听他对汗位的说法', 's'), ('继续走，今天只想认认地图上的新地方', 'w')]),
        ('声望够了，熟悉的王国能收你做封臣。你去宣誓，还是继续以自由旅人的身份走？', 'MAN CLAIM',
         [('去宣誓，想在这片地方有个固定身份', 'r'), ('继续独立，想去哪里就去哪里', 'w')]),
    ]),
    ('下一程按自己的习惯走', '用地图、存档政策和营地菜单比较原版游玩节奏。', [
        ('刚出苏诺，大地图上有个没进去过的村子。你改个目的地去看看，还是先照原计划把货送进城？', 'MAN TRADE',
         [('去新村看看，路过时有点想进去认一认', 'w'), ('先把货送到，手头这趟跑完再逛', 'q')]),
        ('新档要选存档规则。你允许退出时不存，还是让这一档退出时总要存？', 'MAN ORIGIN BUILD',
         [('允许不存，想留一次回头比较选择的机会', 'f'), ('退出就存，想让发生的事一直留在这档里', 'r')]),
        ('老档玩到够久了。营地可以选退隐看结算，也可以离开继续跑图。这次你想怎么收尾？', 'MAN TW',
         [('选退隐，想知道结算里后来过得怎么样', 's'), ('先不退隐，还有没去过的地方想看看', 'w')]),
    ]),
    ('记得自己的哪个开局', '回顾初代人物的过去、外貌和开局留下的第一印象。', [
        ('想起第一张卡拉迪亚存档，你更记得自己捏的那张脸，还是当时选了什么出身？', 'MAN ORIGIN BUILD',
         [('先想到脸，那个样子一直跟着我跑地图', 'a'), ('先想到出身，我还记得一开始给他定的身份', 'r')]),
        ('选学生出身时，开局带的那本书，你更记得抽到了什么，还是读完时的提示？', 'ORIGIN BOOK MAN',
         [('记得抽到的书，一开场就想看包里给了什么', 'c'), ('记得读完，前面读了多久我还有印象', 'g')]),
        ('回想第一次在地图上挑落脚点，你记住的是进了哪座城，还是最初进城想办的那件事？', 'STEAM MAN TOWNS',
         [('记住城名，到现在还能想起大概在哪', 'w'), ('记住那件事，还记得为何选它当第一站', 'q')]),
    ]),
    ('城镇里哪一刻记得最清楚', '复盘价格反馈、村落关系和一次赛事给人的不同乐趣。', [
        ('卖掉一批货之后，你更记得进出两次的差价，还是跑到一个新市集时看到的货？', 'TRADE MAN',
         [('记差价，回头还想看看自己算得准不准', 'f'), ('记新货，看到原先没见过的东西就有印象', 'c')]),
        ('给村里送完麦子再回来时，你更留意关系涨了，还是发现自己已经记住这个村在哪？', 'QUESTS MAN',
         [('更留意关系，看得见帮忙之后有什么变化', 'f'), ('更记得位置，跑熟后路过总想进去看看', 'h')]),
        ('为了竞技大会专程跑过一座城。现在你先想起换路线的那一趟，还是赛后结算出来的那一刻？', 'TOUR TOWNS MAN',
         [('记得那趟路，名单一变就有了新的地方可去', 'w'), ('记得结算，最想知道最后是谁赢了', 'k')]),
    ]),
    ('哪个同伴细节会留下', '从不同同伴、数值面板与旅途中的队伍声音回顾人物偏好。', [
        ('回想第一次跟马尼德同行，你先记起在酒馆听到的话，还是后来队伍多了个人可安排？', 'TOWNS COMP MAN',
         [('记得他说的话，刚认识时的印象还在', 's'), ('记得队伍多了一项安排，能做的事变多了', 'y')]),
        ('回看带过的英雄，你最记得一个人慢慢练起来，还是几个人的各项技能刚好互补？', 'COMP MAN',
         [('记得一个人的成长，我还能想起他怎么加点', 'g'), ('记得那套分工，少一个人总觉得缺点什么', 'b')]),
        ('要说一段卡拉迪亚的酒馆经历，你更愿意讲碰巧遇到谁，还是买了哪本书、后来有什么变化？', 'TOWNS COMP BOOK',
         [('讲遇到了谁，原本没计划遇到这人', 'o'), ('讲那本书，后来读出的加成挺有意思', 'f')]),
    ]),
    ('哪条旧档还会想起', '对照继承人支线、自由旅人经历与退隐尾声。', [
        ('回想艾索娜夫人的剧情，你更记得她和哈劳斯各自怎么说，还是第一次在酒馆打听到她？', 'CLAIM TOWNS ZHCLAIM',
         [('想再听两边怎么说，记得自己犹豫过', 'p'), ('想起第一次听到名字，有了那个消息才去找她', 'w')]),
        ('想起长期保持中立的老档，你更想念跑熟的几个市集，还是去酒馆后偶然改了下一站的时刻？', 'STEAM TOWNS TRADE MAN',
         [('想念那几个市集，进城就知道去哪儿', 'h'), ('想起临时改道，原来没计划还能遇到新事', 'i')]),
        ('在营地退隐过的话，最记得结算给出的分数，还是它说这个角色后来过得怎样？', 'MAN TW',
         [('记得分数，想过下一个档能不能再高一点', 'k'), ('记得后来的生活，像给这段旅程补了个结尾', 's')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    keys = ('V1', 'ALT1', 'ALT2')
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(keys, rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows 初代《骑马与砍杀》1.011 Native 单人版作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.mount-and-blade-original', '骑马与砍杀', ['steam-22100'],
    'Steam Windows 初代单人 Native 1.011（public 1326955）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 22100，Windows 公开构建 1326955，TaleWorlds 初代稳定版 1.011。',
           '使用初代捏脸、出身、五国角色、商店、酒馆、初代村庄委托、存档和营地。地名使用初代简体常用写法。',
           '排除《战团》《火与剑》《霸主》及其他模块特有内容。'),
)]
