"""Dedicated questions for the original Windows release of Tomb Raider: Legend."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/7000/Tomb_Raider_Legend/?l=schinese'
MANUAL = 'https://cdn.akamai.steamstatic.com/steam/apps/7000/manuals/manual.pdf?t=1709843365'
WALK = 'https://tombraiders.net/stella/walks/TR7walk'
REWARDS = f'{WALK}/rewards.html'


def source(key, title, url, fact, limit, kind='firsthand'):
    return dict(id=f'TRLEG_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · Tomb Raider: Legend Windows 本体', STEAM,
           'Crystal Dynamics 的 2006 年 Windows 单人本体，Steam 简中评测已过 50；Steam 本体无简中。',
           '从 App 7000 进入。与 2007 周年纪念版、之后的合集与掌机版分开。', 'official_store'),
    source('CN', '北京娱乐通发行消息 · 古墓丽影：传奇', 'https://www.gamersky.com/news/200607/24870.shtml',
           '当年大陆代理原文用《古墓丽影：传奇》；另有同一代理发布的《古墓丽影7：传奇》。',
           '为大陆 PC 版名称；不能推断 Steam 自带汉化。', 'publisher_press'),
    source('MENU', 'Windows 原版手册 · 读档、重玩和 Extras', f'{MANUAL}#page=4',
           'PC 菜单含继续、存档、重玩完成的章节、难度与限时重玩、庄园、Extras。',
           '首次推进与重玩分开；计时只取故事关，不加庄园计时项目。', 'official_support'),
    source('PDA', 'Windows 原版手册 · PDA 和检查点', f'{MANUAL}#page=8',
           'PDA Data 记录完成时间、限时完成状态与金银铜数量；读档回上一检查点。',
           '不把各项统计写成 Steam 成就；不声称可原地读档。', 'official_support'),
    source('RAD', 'Windows 原版手册 · 望远镜分析和收藏', f'{MANUAL}#page=9',
           '望远镜的 RAD 可识别机关类、可移动物件；收集可解锁服装、插画等内容。',
           '只问屏幕信息、转换观察方式和游戏内收藏。', 'official_support'),
    source('MANOR', 'Legend PC · 庄园场景和物件实录', f'{WALK}/croftmanor.html',
           '庄园技术室的手提电脑打开钩索保险柜，马像附近有望远镜；书房有书本颜色机关，大厅、健身房和泳池能逐步探索。',
           '按已开放的房间回答；书柜、鱼雕像和庄园奖励均为 Legend。'),
    source('GYM', 'Crystal Dynamics · Legend 与 Anniversary 两间健身房',
           'https://www.tombraider.com/news/video-games/wisdom-wednesday-tomb-raider-legend-and-anniversary-gyms',
           'Legend 用磁力钩索移游戏健身房的梯子或横杆；庄园泳池已可游。',
           '不混入周年版的按钮改布局或注水。', 'official_product'),
    source('REPLAY', 'Legend Windows 实录资料 · 奖励、重玩和计时', REWARDS,
           '限时从重玩难度选项进入；常规重玩可补漏；Extras 可看动画、服装、角色资料、原画和物件模型；衣柜可试穿。',
           '只问已达条件内容；首访剧情服装按章节安排，不能提前选。'),
    source('BOL', 'Legend Windows 实录资料 · 玻利维亚蒂瓦纳科', f'{WALK}/01bolivia.html',
           '溪边有岔开的暗洞银奖励，也可沿瀑布方向前进；望远镜可标出倒木等可移动物，遗迹入口有可用钩索移动的亮圆盘。',
           '只问游戏中顺序、视角和可选绕路，不描述现实攀爬步骤。'),
    source('PERU', 'Legend Windows 实录资料 · 秘鲁帕赖索', f'{WALK}/02peru.html',
           '帕赖索有可互动的旧足球、巷子与屋顶奖励、市场雕像旁见安雅；挖掘现场有可玩的阿曼达往事。',
           '剧情相遇固定；可绕路，互动只是屏幕场景。'),
    source('JAPAN', 'Legend Windows 实录资料 · 日本高楼', f'{WALK}/03japan.html',
           '西村楼顶可先转一圈听耳机对话；高楼有霓虹招牌可作游戏平台、会议间有可补的银色物件。',
           '限定日本原版关；不问现实驾车或建筑操作。'),
    source('GHANA', 'Legend Windows 实录资料 · 加纳双水轮', f'{WALK}/04ghana.html',
           '瀑布后神庙有先后恢复的两座水轮；悬空平台、成对石块与可绕路的铜收集。',
           '只用游戏机关、观察与奖励，不写实际水工。'),
    source('KZ', 'Legend Windows 实录资料 · 卡尔波内克计划', f'{WALK}/05kazakhstan.html',
           '房间中的虚构电磁装置能移动悬吊平台，常规出口和金奖励路线可以分开走。',
           '仅谈游戏画面、平台和路线，不教真实电工或武器操作。'),
    source('ENGLAND', 'Legend Windows 实录资料 · 英格兰亚瑟王展馆', f'{WALK}/06england.html',
           '廉价旅游展馆有会说话的展品和石中剑；教授办公室可看笔记，后来进入真正的墓室。',
           '问展览、氛围和支线走法，排除现实探洞或设备驾驶步骤。'),
    source('NEPAL', 'Legend Windows 实录资料 · 尼泊尔与加拉利钥匙', f'{WALK}/07nepal.html',
           '成年劳拉回到开场旧坠机处；雪山碎崖、残骸和找家中旧吊坠的剧情据可玩场景确认。',
           '按实际玩过的剧情回看，不提供现实攀登、事故处理或救援操作。'),
    source('MOMENTS', 'Crystal Dynamics · Legend 关键剧情片段',
           'https://www.tombraider.com/news/video-games/tomb-raider-legend-anniversary-top-5-iconic-moments',
           '开发商的本作回顾展示玻利维亚亮相、在东京与高本见面和结尾 Answers Breed Questions。',
           '周年指文章发布时间，里面的剧情仍属 Legend 2006。', 'official_product'),
    source('ZIP', 'Crystal Dynamics · Zip 的 Legend 角色回顾',
           'https://www.tombraider.com/news/video-games/zips-evolution-through-the-games',
           'Legend 中 Zip 在庄园利用耳机联络提供支持；按现场的劳拉与庄园的对话来回忆。',
           '本作没有为 Zip 分配第二玩家。', 'official_product'),
]


GROUPS = [
    ('瀑布边怎么走', '用玻利维亚的原版岔路、钩索和分析镜，比较探索方式。', [
        ('暗洞银块和正路瀑布', '抓着藤蔓时，左边露出一个暗洞，瀑布后也有路。你先荡去哪边？',
         [('先进暗洞，看看里面有没有藏东西', 'i'), ('沿瀑布走，想先把眼前这段路接上', 'f')], 'BOL'),
        ('倒木前用分析镜', '玻利维亚的倒木横在溪边。先用望远镜分析，还是沿着溪边走近看看？',
         [('先用分析镜，看看哪些东西能动', 'navigation_information_review'), ('走近看，想先看清倒木和平台怎么挨着', 'i')], 'BOL RAD'),
        ('亮圆盘与溪边漏项', '到了遗迹入口，亮圆盘挡着门。你现在用钩索拉开，还是回去查刚略过的溪边？',
         [('拉开圆盘，想先看看遗迹里面', 'i'), ('回溪边，不想等通关再来补一路的收集', 'f')], 'BOL REPLAY'),
    ]),
    ('到帕赖索先做什么', '比较秘鲁可选小物件、街道和补收集的时间。', [
        ('街上足球或市场会面', '到了帕赖索，路上有个可以踢的旧足球。你停下来玩两下，还是直接去广场见安雅？',
         [('踢两下，想听听街上会有什么反应', 'i'), ('去找安雅，想先把会面接上', 'f')], 'PERU'),
        ('屋顶巷子和广场雕像', '耳机里说安雅在广场雕像旁。你先绕上巷口的屋顶，还是先走到雕像那里？',
         [('先上屋顶，想看街后还有什么', 'i'), ('先去雕像，我想听两人多年后见面说些什么', 'r')], 'PERU ZIP'),
        ('旗杆阳台与出镇摩托', '重玩秘鲁时，阳台的银奖励还漏着。你先去补它，还是继续往出镇那段走？',
         [('补阳台，反正这次又走到广场了', 'f'), ('往出镇走，今天想再看一遍回到挖掘场的剧情', 'a')], 'PERU REPLAY'),
    ]),
    ('东京高楼看哪里', '把屋顶对话、房间收藏和霓虹平台写成独立场景。', [
        ('西村楼顶耳机闲话', '电梯开在西村楼顶。你先绕一圈听耳机里怎么说，还是去找跨楼路线？',
         [('绕一圈，想听他们怎样认出高本那栋楼', 'r'), ('直接找路，到了屋顶就想赶快动起来', 't')], 'JAPAN ZIP'),
        ('会议室柜子或主路大屏幕', '办公室里有大屏幕，会议区柜子还没看。你往屏幕那边走，还是先开柜找银奖励？',
         [('去看大屏，想弄明白下一段路在哪', 'navigation_information_review'), ('先找银奖励，都走到这里了就多查一处', 'f')], 'JAPAN'),
        ('看霓虹立面再移招牌', '楼外的霓虹招牌能拉成平台。你先把镜头抬高看整面墙，还是先拉眼前那块？',
         [('先抬镜头，想看清接下来几级的位置', 'navigation_information_review'), ('先拉近处那块，看它一动就知道怎么走', 't')], 'JAPAN'),
    ]),
    ('机关旁要不要绕路', '以三个原版章节的特有机关和可玩探查判断行动顺序。', [
        ('加纳空水池找铜或动石块', '加纳的水池还没进水，石块悬在上面。你先到角落找铜奖励，还是先看哪块石头能动？',
         [('去角落，想一并看看空池里还有什么', 'i'), ('看石块，想先弄懂水池怎么给下一段开路', 'navigation_information_review')], 'GHANA'),
        ('卡尔波内克吊台与金奖励', '哈萨克斯坦实验室的吊台可以移到出口，也能挪向金奖励那边。你先试哪边？',
         [('先去金奖励那边，愿意多挪几次看看', 'i'), ('先对准出口，今天想把实验室走完', 'f')], 'KZ'),
        ('展品有声音或沿着展馆继续走', '英格兰旧展馆的展品按了会说话。你会停下多按几个，还是继续找后面的房间？',
         [('多按几个，想听阿利斯特怎么吐槽', 'r'), ('继续找房间，想知道真墓入口藏在什么地方', 'i')], 'ENGLAND'),
    ]),
    ('庄园里先去哪', '限定 Legend 的技术室、书本和泳池，比较尝试、规划和探索。', [
        ('Zip 的笔记本与楼上书房', '庄园的技术室有台笔记本，楼上书房也开了。你先去哪？',
         [('去技术室，想看看笔记本能打开什么', 'creative_edit_trial'), ('上楼看书房，想先弄清走廊通哪几个房间', 'navigation_information_review')], 'MANOR'),
        ('书架彩书的顺序', '读过泳池的线索后，书架上几本彩书可以按。你先按想到的顺序试，还是回想提示再动？',
         [('先试一遍，想直接看看书架怎么回应', 'creative_edit_trial'), ('先回想提示，想把几个颜色对上', 'navigation_information_review')], 'MANOR'),
        ('已经有水的泳池和横杆', '庄园泳池本来就有水，健身房的横杆也能用钩索拉动。你先下水转一圈，还是去练健身房？',
         [('先去游一圈，想看看池边雕像是什么样', 'a'), ('先进健身房，想把一条没练好的路线走顺', 't')], 'MANOR GYM'),
    ]),
    ('重玩用哪种规则', '仅对 Legend 已完成的剧情关使用 Replay Level 的真实选项。', [
        ('玻利维亚回收或计时', '重玩玻利维亚时，银奖励还差一个。你开普通难度慢慢找，还是先试一把计时？',
         [('走普通，能慢慢回头看瀑布和洞口', 'i'), ('试计时，想看熟悉的路能不能接顺', 't')], 'REPLAY MENU BOL'),
        ('加纳和尼泊尔限时二选', '加纳和尼泊尔的计时都开了。只选一关，你想跑水轮，还是跑雪山平台？',
         [('加纳，想试试能不能跟上水轮的节奏', 't'), ('尼泊尔，想试试换到雪山后怎么安排这一路', 'i')], 'REPLAY GHANA NEPAL'),
        ('时间差一点要重试或练', '计时的英格兰差一点没过。你马上用同一设置再跑，还是回普通找刚才耽搁的地方？',
         [('再跑一次，刚才哪里没接上我还记得', 't'), ('回普通，先把卡住的那段单独看一遍', 'navigation_information_review')], 'REPLAY ENGLAND'),
    ]),
    ('额外内容先看哪样', '用菜单中实际解锁的影片、美术和服装衡量玩家偏好。', [
        ('日本晚装或原来的套装', '已经解锁日本关的晚装。接下来重玩时，你会穿它跑一次，还是留常用那身？',
         [('换晚装，想看看熟悉场景换身衣服是什么感觉', 'creative_edit_trial'), ('留常用的，我更喜欢一路都习惯那身样子', 'p')], 'REPLAY JAPAN'),
        ('铜齐后的原画或影片', '拿齐一关的铜奖励，Extras 也有旧影片。你先翻新原画，还是重看那段剧情？',
         [('先看画，想找我在关里没留意的细节', 'a'), ('先看影片，想把刚才没想明白的人物关系听清楚', 'r')], 'RAD REPLAY'),
        ('庄园试穿或翻服装图', '解锁庄园的黑色套装后，你会进卧室试穿走两步，还是打开 Extras 看一眼就继续剧情？',
         [('进卧室试穿，想看角色动起来是什么样', 'creative_edit_trial'), ('菜单看一眼就走，我更想马上接下一个章节', 'f')], 'MANOR REPLAY'),
    ]),
    ('遇到卡住的地方怎么处理', '通过可读提示和检查点比较继续摸索、读面板、暂存。', [
        ('加纳双轮的一动一静', '加纳第一座水轮转了，第二座还停着。你先看动画里哪些地方跟着动，还是直接去看静止水轮？',
         [('等画面转完，想看两边有什么区别', 'navigation_information_review'), ('直接去第二座附近，想亲自找还有哪段没通', 'i')], 'GHANA'),
        ('尼泊尔键位提示或直接重试', '尼泊尔残骸的按键动画刚错了一次。你马上重试，还是停一下，想清哪一幕跳出提示？',
         [('马上重试，刚看到的节奏还记得', 't'), ('停一下想想，想下回认得那一幕', 'navigation_information_review')], 'NEPAL PDA'),
        ('PDA 核对或落一个存档', '刚到新检查点，就想起上一段可能漏了东西。你先翻 PDA 的收集数，还是另存一份继续走？',
         [('翻 PDA，想知道这一关还差几件', 'management_status_review'), ('另存再走，留着现在这份进度比较踏实', 'f')], 'PDA MENU'),
    ]),
    ('最记得哪个人或哪段旧事', '回顾传奇与母亲、阿曼达、耳机伙伴和高本有关的实际剧情。', [
        ('童年事故与成年回到残骸', '开头看见小时候的劳拉，后来又回到尼泊尔残骸。两段里哪段更让你记得她为什么回来？',
         [('小时候那段，我一直想知道她和母亲后来怎样', 'r'), ('成年回去那段，现场和记忆拼上了才有感觉', 'i')], 'BOL NEPAL'),
        ('秘鲁见安雅和切到阿曼达回忆', '秘鲁一段先见安雅，后来亲手玩到阿曼达的旧事。你更容易想起哪一幕？',
         [('见安雅，那种隔了很久又面对面挺动人', 'r'), ('挖掘场旧事，变成自己走进去后就记住了', 'a')], 'PERU'),
        ('Zip 耳机和宴会剑碎片', '回想《传奇》的对话，更容易想起 Zip 在耳机里插话，还是东京宴会上与高本相见？',
         [('Zip 的插话，感觉一路有人一起见到这些事', 'b'), ('东京相见，很想知道下一句话会把故事带去哪', 'i')], 'ZIP MOMENTS JAPAN'),
    ]),
    ('哪处环境一眼认得', '比较原版地图的颜色、地形、空间变化和展览声画。', [
        ('东京高楼与加纳瀑布', '只放一张无字截图，你更想留东京霓虹的楼面，还是加纳瀑布后的神庙？',
         [('东京，记得招牌一层层亮上去的样子', 'a'), ('加纳，记得沿水边走着才看出那儿还有一层', 'i')], 'JAPAN GHANA'),
        ('旧展馆和真墓', '英格兰这一关，更留在你脑子里的是带音效的旧展馆，还是后来看到真正的墓？',
         [('旧展馆，喜欢那种认真介绍却又不太像真的布景', 'a'), ('真墓，进去那一刻才觉得碎片都拼上了', 'i')], 'ENGLAND'),
        ('室内电磁台和室外雪崖', '哈萨克斯坦室内的悬吊平台，和尼泊尔开场的碎崖，哪段你更能凭记忆画个大概？',
         [('悬吊平台，我还记得中间哪儿有个大空当', 'navigation_information_review'), ('尼泊尔碎崖，记得从上头望下去那一整片雪', 'a')], 'KZ NEPAL'),
    ]),
    ('完成一关后想记住什么', '围绕 PDA 真实数据、时间反馈及已解锁的物件。', [
        ('时间完成标志和三色齐全', 'PDA 同时记最快时间和金银铜。回看玻利维亚时，你更想先看到计时过了，还是三色收齐？',
         [('先看计时，记得哪一段终于没有停下来', 't'), ('看三色齐全，想知道以前漏下的有没有补完', 'f')], 'PDA BOL REPLAY'),
        ('追一件想穿的或先补同关收集', '回想为服装重玩的一次，你喜欢终于穿到想要的那件，还是把原本缺的奖励一并找齐？',
         [('穿到想要的那件，试出来喜欢就够了', 'a'), ('一关找齐，原本漏零碎的地方都合上了', 'f')], 'REPLAY RAD'),
        ('印象深的是画中机关或第一次结果', '重看某一关的结果，你更想打开关卡原画，还是翻 PDA 看那次具体用了多久？',
         [('打开原画，想看看当时经过的地方原本怎么画', 'a'), ('翻 PDA，我想对照自己那次花的时间', 'game_recording')], 'REPLAY PDA'),
    ]),
    ('什么让你还想再试一段', '回忆 Legend 的平台手感、故事回看和环境互动。', [
        ('晃起来的加纳水轮或终于过雪崖', '挑一段愿意再玩的动作，你选跟着加纳水轮转上去，还是在尼泊尔过那几段断崖？',
         [('选水轮，想再感受画面自己动起来的节奏', 't'), ('选断崖，想再找一次几处落点之间怎么连', 'navigation_information_review')], 'GHANA NEPAL'),
        ('回看高本谈话或回楼顶', '再打开东京这一关，你先想重看宴会见高本，还是回霓虹底下自己走那段？',
         [('重看宴会，想多听一遍他们是怎么说到剑的', 'r'), ('回楼顶，记得第一次走到高处的感觉', 'a')], 'MOMENTS JAPAN REPLAY'),
        ('庄园书本机关还是瀑布后的洞', '如果只带朋友看十分钟，你带他进庄园看彩书，还是回蒂瓦纳科看旁边那个暗洞？',
         [('去庄园，想让他也试试猜书架的顺序', 'creative_edit_trial'), ('去暗洞，想让他看看一偏离主路就发现了什么', 'i')], 'MANOR BOL'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TRLEGPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'TRLEG_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 2006 Windows《古墓丽影：传奇》本体玩过的情境作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='tombraiderlegendpc', title='古墓丽影：传奇', game_ids=['steam-7000'],
              scope='Windows 原版《古墓丽影：传奇》，2006 年本体故事、庄园、PDA、重玩和奖励。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['大陆发行名为“古墓丽影：传奇”，也叫古墓丽影7：传奇。Steam 本体的简中评论超过门槛，游戏自身语言列表未列简体中文。',
                               '庄园已有泳池水位，健身房用磁力钩索改变路线；计时从已完成的故事关重玩中选。范围排除周年版玩法、掌机、合集附加项和模组。',
                               '每次答 12 道专属与 4 道跨游戏题，最多补问 2 道；专属题每槽有两种替代。'],
              modes=[dict(id='default', label='古墓丽影：传奇 · 2006 PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
