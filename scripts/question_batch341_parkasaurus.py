from question_authoring import SIGNALS, pack


PREFIX = 'PA591460'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Washbear Steam 简中《恐龙乐园》', 'https://store.steampowered.com/app/591460/Parkasaurus/?l=schinese', 'developer', 'Windows 正式本体、简中名、展区经营、游客与战役。', '仅本体和免费更新。'),
    reference('BUILD', 'Steam Windows public 14392464', 'https://steamdb.info/app/591460/depots/', 'store_build_history', '2024-05-28 公开 Windows 构建，含免费玩具。', '排除测试或主机移植分支。'),
    reference('TOYS', 'Washbear 2024 免费玩具与帽子公告', 'https://steamcommunity.com/app/591460/allnews/', 'developer', '排球、小黄鸭、泰迪熊、免费帽子和对应展区饰品。', '只问卡通展品。'),
    reference('PRIVACY', 'Washbear 展区隐私说明', 'https://store.steampowered.com/news/posts/?appids=591460&enddate=1531842881', 'developer', '观看区、遮挡、恐龙和游客各自的展区指标。', '实际正式机制由运营实录交叉确认。'),
    reference('CAMPAIGN', 'PC 正式战役逐图经营实录', 'https://www.neoseeker.com/parkasaurus/walkthrough/CampaignMode', 'firsthand_gameplay', '热带岛、马丘比丘、海滨度假区、独立目标、修船加成。', '只问本体经营和过关条件。'),
    reference('PARK', 'PC 正式游客经营实录', 'https://www.neoseeker.com/parkasaurus/walkthrough/ParkManagement', 'firsthand_gameplay', '捐款箱、餐饮、厕所、长椅、逐日评价及爱心和科技。', '均为游戏内的经营选择。'),
    reference('EXHIBIT', 'PC 正式展区与主题实录', 'https://www.neoseeker.com/parkasaurus/walkthrough/Exhibit', 'firsthand_gameplay', '沙地、泥地、草地、展区数据、配套景观、员工门。', '只描述画面和管理面板。'),
    reference('APPEAL', 'PC 展区吸引力、恐龙戴帽菜单', 'https://www.neoseeker.com/parkasaurus/walkthrough/Appeal', 'firsthand_gameplay', '吸引力、隐私、帽子商店、帽子装备槽与蛋信息。', '不使用生物培育方法。'),
    reference('SHIP', 'PC 正式修船技能面板', 'https://www.neoseeker.com/parkasaurus/walkthrough/Ship_Repair', 'firsthand_gameplay', '用飞船零件换免费蛋、员工经验和捐款箱增幅等虚构奖励。', '只问已实装按钮和玩法。'),
    reference('SANDBOX', 'PC 自定义和沙盒菜单实录', 'https://parkasaurus.fandom.com/wiki/Sandbox', 'firsthand_gameplay', '标准/沙盒/恐龙大亨、自定义场地、免费游戏道具蛋设置。', '仅游戏内道具放置。'),
    reference('EGG', 'Steam PC 沙盒恐龙蛋界面实录', 'https://steamcommunity.com/app/591460/discussions/0/3338785229797191310/', 'firsthand_gameplay', '已有的卡通蛋可从恐龙标签摆放，出现小恐龙，商店能拿已解锁品种。', '只用道具库存和画面。'),
    reference('PTT', '正式 PC 简中文玩家经营实录', 'https://www.ptt.cc/bbs/Steam/M.1608600863.A.C76.html', 'firsthand_gameplay', '商店街、研究树、银行兑换、图鉴、展区水分海拔、员工安排。', '仅使用界面和虚构经营。'),
    reference('SCIENCE', 'Washbear 正式发布更新', 'https://store.steampowered.com/news/posts/?appids=591460&enddate=1598108096&feed=steam_community_announcements', 'developer', '银行可换三种游戏货币、更多恐龙玩具。', '无现实会计或生物指导。'),
    reference('TREES', 'PC 爱心与科技解锁实录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2958947387&l=english', 'firsthand_gameplay', '双研究树、展区主题选单、员工以及修船技能。', '只用基础展区和员工；不提供代码或生物内容。'),
    reference('BUILDINGS', 'PC 游戏建筑和研究站实录', 'https://parkasaurus.fandom.com/wiki/Buildings', 'firsthand_gameplay', '科学家在研究站拿科技、雕像和拍照亭等游客设施。', '不使用付费展项。'),
    reference('INTRO', 'PC 正式前后基本界面实玩记录', 'https://gamingtrend.com/previews/parkasaurus-first-impressions-the-dinosaur-park-management-game-that-has-stolen-my-heart/', 'firsthand_gameplay', '起始道具蛋、围栏、商店和探险小游戏。', '用正式版文字证据再次校对同项。'),
    reference('PHOTO', 'Washbear 官方拍摄视角说明', 'https://store.steampowered.com/news/posts/?appids=591460&enddate=1587826238&feed=steam_community_announcements', 'developer', '全园、随身、自由相机、恐龙视角可供拍照。', '只讨论游戏镜头。'),
]


SLOTS = [
    ('开园先选哪张图', '区分自定义、独立战役任务和恐龙大亨。', [
        ('第一次玩《恐龙乐园》，你先开热带岛的战役目标，还是进自定义公园把第一片展区摆出来？', 'STEAM CAMPAIGN SANDBOX',
         [('开热带岛，想先知道这座园要完成哪几件事', 'q'), ('开自定义，想照自己想好的样子画地', 'b')]),
        ('马丘比丘和海滨度假区都能选时，你先试岩地的展区，还是先去海边经营游客评分？', 'CAMPAIGN STEAM',
         [('去马丘比丘，想看看岩地能做出什么样', 'w'), ('去海滨度假区，想把每天的游客评分拉起来', 'p')]),
        ('想开一座新园。你开普通资金的恐龙大亨，还是开更容易造东西的自定义沙盒？', 'SANDBOX TREES STEAM',
         [('开大亨，想从只能买几样东西开始做', 'g'), ('开沙盒，想把脑子里的展区样子先画完', 'b')]),
    ]),
    ('展区里哪一处先动', '通过隐私、地形及装饰面板问真实取舍。', [
        ('游客都挤在同一侧，恐龙的隐私条掉了。你加草丛挡住一段，还是先试着把参观路线换到另一侧？', 'PRIVACY APPEAL EXHIBIT',
         [('加草丛，先给它留块能躲起来的地方', 'o'), ('换路线，想让游客还能看见展区的一角', 'r')]),
        ('泥地的展区还差一点才达到想要的群落。你先按图鉴调整水分，还是把现有地形保住并换成更合适的展出对象？', 'PTT EXHIBIT APPEAL',
         [('改水分，已经想好要给这只恐龙住', 'q'), ('留地形，刚挖好的这片水塘看着顺眼', 'b')]),
        ('展区边上还有一条空地。你扩进去让恐龙多点空间，还是留给绕行的游客步道？', 'EXHIBIT PARK',
         [('并入展区，想把里面的活动空间放宽些', 'o'), ('留给步道，这一侧还有很多地方想让游客走到', 'g')]),
    ]),
    ('游客刚进园先补什么', '用餐饮、捐款及游客评价三个现场选择。', [
        ('热带岛的预算暂时只够添一项。你在有人停留的展区旁加捐款箱，还是先放一个餐饮摊？', 'PARK CAMPAIGN BUILDINGS',
         [('加捐款箱，想让停下来的人也能给园里留点钱', 'g'), ('放餐饮摊，好几条反馈已经在说想买吃的', 'o')]),
        ('海滨度假区的游客走很久才到第二片展区。你先加长椅，还是先把附近的临时厕所换掉？', 'PARK CAMPAIGN',
         [('加长椅，路上能有个地方坐一会儿', 'o'), ('换厕所，这个设施确实在每日反馈里出现了', 'q')]),
        ('今天结算说游客待的时间变短。你先查游客面板看需求，还是看看下一张科技能开的设施？', 'PARK TREES',
         [('查需求，要知道是哪个数字先掉了', 'p'), ('看科技，想先知道现在有没有新设施可用', 'i')]),
    ]),
    ('已有的恐龙蛋先放哪', '只用虚构库存、蛋的信息与画面道具。', [
        ('开园送了一颗恐龙蛋。围场能用了，装饰还没铺好。你现在放蛋，还是等布置完再放？', 'STEAM INTRO EGG',
         [('现在放，想让第一只小恐龙早点到园里', 'f'), ('等布置齐了再放，想给它留个我满意的地方', 'b')]),
        ('商店里有两种已解锁的蛋。你先选适合现成展区的，还是先选喜欢的恐龙再为它留一片地？', 'EGG EXHIBIT SANDBOX',
         [('选现成展区能用的，很快就能放进去', 'q'), ('选喜欢的那只，愿意为它再做一片展区', 'o')]),
        ('沙盒库存有两颗蛋，一颗对应已经展出的类型。你先放熟悉的那颗，还是打开信息去看看没养过的另一颗？', 'SANDBOX EGG APPEAL',
         [('先放熟悉的，想把那片展区慢慢做完整', 't'), ('先看另一颗，想认认以前没见过的恐龙', 'w')]),
    ]),
    ('爱心和科技优先换什么', '以两棵游戏研究树和银行做不同选项。', [
        ('爱心树可以开一组展区植被，也能开新玩具。爱心点只够一项，这回先点哪个？', 'TREES EXHIBIT TOYS',
         [('先开植被，想把几座展区的颜色配齐', 'b'), ('先开玩具，想看恐龙实际会去玩哪种', 'o')]),
        ('科技点够投一项。你升级研究站让科技来得快些，还是让游客先用上能开的新设施？', 'BUILDINGS PARK TREES',
         [('升级研究站，后面还有一整排想开', 'g'), ('开游客设施，眼下有人已经能用到', 'f')]),
        ('你在银行能换到一点缺的科技。要现在用富余金币换，还是等研究站产出、把金币留给建设？', 'SCIENCE PTT BUILDINGS',
         [('现在换，正好能开等了好几天的图标', 'q'), ('等研究站，另一头的施工也要用钱', 'y')]),
    ]),
    ('员工这个位置先补谁', '只用员工岗位、展区出入口和游戏研究。', [
        ('能再雇一个员工。你先招科学家给研究站补班，还是招清洁工看看园区的游客步道？', 'BUILDINGS PARK PTT',
         [('雇科学家，几个新设施还卡在科技点上', 'g'), ('雇清洁工，想让常用的游客路先干净些', 'o')]),
        ('展区扩建后，入口门还在老地方。你另放一扇门方便员工进去，还是保留旧门并先修完展区其他部分？', 'EXHIBIT PARK',
         [('添门，员工看得见的路想先安排好', 'r'), ('保留旧门，想先把里面需要的东西配起来', 'b')]),
        ('准备结算前，研究站闲着，探险界面也缺人。你让空闲员工留园，还是派去游戏挖掘小游戏？', 'BUILDINGS PTT INTRO',
         [('留在园里，把这段时间的研究点先补上', 'q'), ('去挖掘，我想看看这次能翻出哪几个道具', 'i')]),
    ]),
    ('展区的最后一格怎么用', '用实际免费玩具、帽子和拍照装饰面板问不同创作。', [
        ('新玩具栏里有排球和小黄鸭。刚搭好的展区只留了一个位置，你先试哪个？', 'TOYS EXHIBIT',
         [('放排球，想看看空地上摆圆球的样子', 'i'), ('放小黄鸭，配一旁那段水池看着顺眼', 'b')]),
        ('帽子店新开了一顶，你的第一只恐龙还戴着旧帽。你换新帽预览，还是把这顶留给下一只？', 'TOYS APPEAL PTT',
         [('给第一只换上，想看看熟面孔戴新帽什么样', 'i'), ('留给下一只，原来那顶已经习惯了', 't')]),
        ('访客看完剑龙会从这条路出去。你给这里摆剑龙拍照亭，还是留空间让更多人停下来看围场？', 'BUILDINGS EXHIBIT PARK',
         [('摆拍照亭，想让这里有跟展区对应的东西', 'b'), ('留出空地，大家想看久一点也有地方站', 'o')]),
    ]),
    ('修船零件这回用在哪', '通过本体战役公共零件、附加奖励和路线预算问抉择。', [
        ('飞船零件够开一项。你选新园开局加一颗蛋，还是选扩大捐款箱可收的金额？', 'SHIP CAMPAIGN',
         [('加一颗蛋，想让下一座园早点有两片展区可想', 'b'), ('扩大捐款箱，喜欢让这座园往后自己赚钱', 'g')]),
        ('战役有额外飞船零件的目标时间。你早一点收工争取零件，还是再留几天把这座园的样子做好？', 'CAMPAIGN SHIP',
         [('早点收工，这点零件对后面开园很有用', 'f'), ('多留几天，有个展区还没做成想要的样子', 'b')]),
        ('修船页能加快员工拿经验，也能让工资更低。只够开一项，你这回先挑哪一个？', 'SHIP PTT',
         [('加经验，园里那几位已经想长期留下', 'o'), ('降工资，下一张图想让预算松一点', 'q')]),
    ]),
    ('第一座园最先想起什么', '回顾岛屿、卡通首个展出、不同战役目标。', [
        ('热带岛建到后面，你最想再看水边铺出去的步道，还是岛上刚开的第一个展区？', 'CAMPAIGN PARK',
         [('看水边，走到园外一样能想起那段路', 'w'), ('看第一片展区，毕竟是看着它从空地变出来的', 'b')]),
        ('第一只小恐龙出现时，你先记得它在围场里乱跑，还是才想起真的要给一座园定规矩了？', 'EGG INTRO EXHIBIT',
         [('记得它跑出来，第一次跟着它的镜头看了好久', 'o'), ('记得该顾好展区，从这一刻才有事情要管', 'g')]),
        ('玩过海滨度假区后，你更记得那天的游客好评，还是把几间最常用的设施修出来的过程？', 'CAMPAIGN PARK',
         [('记得评价，几天等到满意的分数', 'c'), ('记得设施，知道哪些是按游客反馈加上的', 'o')]),
    ]),
    ('展区哪个细节忘不了', '用正式展区视角、主题完成和道具选色回顾。', [
        ('同一个展区可以拍全景，也能近距离跟一只恐龙。你想留的是整片展区，还是那一帧恐龙正看镜头？', 'PHOTO EXHIBIT',
         [('留全景，想把围栏、树和游客走过的路都留住', 'b'), ('留恐龙的近照，那个表情我现在还能想起来', 'o')]),
        ('第一次满足主题条件时，你更记得最后补的装饰，还是信息页跳出来的主题效果？', 'TREES EXHIBIT PTT',
         [('记得装饰，那会儿为了合主题换过好几样', 'b'), ('记得效果，面板终于认可这片展区', 'c')]),
        ('给恐龙换过帽后，你最想找回最合它颜色的一顶，还是最早那个一看就能认出它的搭配？', 'APPEAL TOYS',
         [('找最合颜色的，配起来像自己有想过的造型', 'b'), ('留最早的，看帽子就能想起那只恐龙', 'o')]),
    ]),
    ('经营数据哪项留在脑子里', '回顾银行、配套商店及工作安排的具体反馈。', [
        ('银行初次换出能用的科技点，你更记得接着开出的那个设施，还是原来存下的钱终于有个去处？', 'SCIENCE PTT TREES',
         [('记得设施，回园马上就能看见新东西', 'b'), ('记得那笔钱，之前一直在等缺的这个资源', 'q')]),
        ('园区热闹起来后，有两个营业点很常用。你更记得游客停下捐款的地方，还是最先排起队的摊位？', 'PARK BUILDINGS',
         [('记得捐款处，大家看完那片展区才会过去', 'o'), ('记得摊位，我第一次发现那条步道真热闹', 'g')]),
        ('想起园里第一位科学家，你更记得研究点从零慢慢涨，还是先想起把研究站造到了园里哪个角？', 'BUILDINGS PTT',
         [('记得涨点，终于能给开不了的图标攒起来', 'c'), ('记得站的位置，那一片是先想好才建的', 'r')]),
    ]),
    ('收档后还想重开哪种体验', '从自定义规则、额外修船目标和已实装新玩具回顾。', [
        ('沙盒试完几种围场后，你想把最古怪的场子继续做大，还是换回普通资金从一片空地开始？', 'SANDBOX EXHIBIT',
         [('继续做大，还想看看这片场子能变成什么样', 'i'), ('换普通资金，想试试手上紧的时候怎么开工', 'p')]),
        ('以前拿到飞船零件时，你更想重看那关刚收工的园区，还是翻修船页想想这一点用了什么？', 'SHIP CAMPAIGN',
         [('看园区，记得当时哪几件事是赶着做完的', 's'), ('看修船页，这一点以后帮了自己的几个新园', 'g')]),
        ('用过更新加的免费玩具后，你想回看恐龙经过泰迪熊的画面，还是留一张全园玩具分布的照片？', 'TOYS PHOTO EXHIBIT',
         [('看泰迪熊那一格，只想留下最可爱的画面', 'o'), ('留全园照片，各处放了什么都想看得出来', 'b')]),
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
            'interpretation_boundary': '按 Steam Windows《恐龙乐园》的虚构展区、本体战役与免费内容作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.parkasaurus', '恐龙乐园', ['steam-591460'],
    'Steam Windows 本体（public 14392464，含免费玩具）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 591460，商店官方简中名《恐龙乐园》。题包采用本体战役、虚构沙盒、地图和经营。',
           '蛋仅作游戏物品和画面节点，按虚构库存、展区和已经解锁的内容作答。',
           '不要求付费 Sea Monsters、Ice Age 扩展或其他平台的 Dinoluxe。'),
)]
