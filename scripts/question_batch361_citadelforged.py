from question_authoring import SIGNALS, pack


PREFIX = 'CITA'
NEWS = 'https://store.steampowered.com/news/posts/?appids=487120'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Blue Isle Steam 正式版与繁中说明', 'https://store.steampowered.com/app/487120/Citadel_Forg?l=tchinese', 'official_store', '原生 Windows 正式本体、单人、伊格诺斯、魔法城堡、驯养、扫帚和《城塞：火焰之煉》称呼。', '仅 487120 单个正式作品。'),
    reference('BUILD', 'Steam Windows 公开版本与分支', 'https://steamdb.info/app/487120/depots/', 'platform_metadata', 'public 6394331，2021-03-17，Windows 正式版数据。', '用来核对 Windows 版次。'),
    reference('CN', 'Steam 简体中文商品和评测', 'https://store.steampowered.com/app/487120/Citadel_Forged_with_Fire/?curator_clanid=35561694&l=schinese', 'official_store', '简中商店及 320 篇简中评测；PC 作品明确。', '评测统计为查到的商品页快照。'),
    reference('CNAME', '3DM 历史 PC 中文报道', 'https://www.3dmgame.com/news/201707/3669810.html', 'community_evidence', '通用简中名《堡垒：火焰之炼》。', '仅核汉语名，正式玩法按最终公开版。'),
    reference('SERV', 'Blue Isle 服务器公告和单人保留', 'https://steamcommunity.com/app/487120/allnews/', 'developer', '官方移除部分服务器；支持单人游戏和私人服务器。', '不推断目前官服的可连接性。'),
    reference('INTRO', 'Blue Isle 三座起始小镇与任务', NEWS + '&enddate=1527102676', 'developer', 'Heathclyffe、Raincourt 和 Eastreach 的新手位置及 NPC、传送塔路线。', '该地图继续用于正式 PC。'),
    reference('REIGN', 'Blue Isle Reignited 正式内容', NEWS + '&enddate=1536084864&feed=steam_community_announcements', 'developer', '魔法精华、知识点、耕种界面、烹饪和正式版保留的内容。', '讨论魔法道具、数值与虚构游戏菜单。'),
    reference('FULL', 'Blue Isle 1.0 正式版和采收界面', NEWS + '&enddate=1578420632&feed=steam_community_announcements', 'developer', '2019 正式版本及种植地一键播种、采收、储物柜和工作台。', '限正式公开版本。'),
    reference('MAP', '伊格诺斯正式版地图实机', 'https://www.youtube.com/watch?v=isBt66xIvdw', 'firsthand_gameplay', '扫帚鸟瞰、地图路线与从低地看伊格诺斯的视角。', '官方 1.0 已发售的实机。'),
    reference('PCPLAY', '2021 Steam PC 新人实机', 'https://www.youtube.com/watch?v=2g2JjSGBRd0', 'firsthand_gameplay', '出生、属性、知识树、传送塔、工作台与建造、巨石、驯养。', '依据时间轴 03:12、08:19、22:36、23:34、25:07、32:40、44:33。'),
    reference('SOLO', '单人设置与视角实地使用', 'https://www.opiumpulses.com/article/335/citadel-forged-with-fire-review', 'firsthand_gameplay', '单人可调资源、经验和房屋衰减，PC 捏人。', '单人可通用，具体设置看所建存档。'),
    reference('STAT', '制作人访谈：属性、镜头和私服规则', 'https://www.mmorpg.com/interviews/citadel-forged-with-fire-interview-blending-mmos-and-open-world-into-one-experience-2000106609', 'developer', '属性点可加魔力及负重，第三人称、单服家族及用户自建。', '属性与正式实机参照，社交题只用已实装项目。'),
    reference('LOOK', 'Blue Isle 角色编辑上线说明', NEWS + '&enddate=1533921876', 'developer', '角色新发型与各部位外观滑杆，等同游戏属性。', '编辑器用于新建角色。'),
    reference('DECOR', 'Blue Isle 屋内摆件与飞行道具', NEWS + '&enddate=1508449012', 'developer', '桌椅、床、桶、装饰大理石和扫帚道具。', '与 2021 正式实机交叉确认。'),
    reference('HOUSE', 'Blue Isle 家族界面与成员名单', NEWS + '&enddate=1557951305&feed=steam_community_announcements', 'developer', 'House 成员与邀请、造型、飞行以及游戏内交谈。', '仅已在私人服务器或多人世界时适用。'),
    reference('TAME', 'Blue Isle 鞍具和驯养图鉴', NEWS + '&enddate=1501020486', 'developer', '虚构随从可跟随、建造中交互与配鞍乘骑。', '描述已驯服、可装鞍的状态。'),
    reference('DYE', 'Blue Isle 等级、染色和伙伴物件', NEWS + '&enddate=1595523883&feed=steam_community_announcements', 'developer', '伙伴随时间产生物件、角色和伙伴染色，早期到后期的任务线。', '使用进入正式分支的更新，不写现实生物培养。'),
    reference('SOUL', 'Blue Isle 乌姆布拉免费内容', NEWS + '&appgroupname=Citadel&enddate=1613077240&feed=steam_community_announcements', 'developer', '通电随从收容装置保持驯养时间，另有供养装置、新地形与任务。', '装置已解锁和通电时适用。'),
    reference('FERTILE', 'Blue Isle 肥沃种植地', NEWS + '&enddate=1564606850&feed=steam_community_announcements', 'developer', '肥沃种植地与普通种植地的生长速度、容量和进程区别。', '两类虚构地块已解锁时适用。'),
    reference('POOLS', 'Blue Isle 复原池、传送设备和魔力', NEWS + '&enddate=1611154761&feed=steam_community_announcements', 'developer', '新手区魔力池和生命池、飞行饰品、游戏传送与备用道具。', '全为游戏 UI，不推断现实行为。'),
]


SLOTS = [
    ('第一次落脚选什么', '用出生区、角色外观和单人设置区分进入游戏的偏好。', [
        ('新档要在 Heathclyffe、Raincourt 和 Eastreach 选起点。你会回熟悉的镇，还是开个没走过的起点？', 'INTRO PCPLAY MAP',
         [('回熟悉的镇，想跟着任务顺顺当当出门', 'q'), ('选没走过的镇，看看起始景色和 NPC', 'w')]),
        ('新角色已经捏好了发型。你会再调五官和身形，还是直接到伊格诺斯开荒？', 'LOOK SOLO PC',
         [('再多留一会，把学徒的样子捏到顺眼', 'a'), ('进世界，捏人过得去就想开始找路', 'w')]),
        ('重开单人档时，资源获得量和经验速度都能调。你更想先改哪项？', 'SOLO SERV STAT',
         [('多一点材料，想把城堡搭完再说', 'y'), ('经验快一些，想早点开更多知识树选项', 'g')]),
    ]),
    ('学徒该把点数用在哪', '知识树、属性和虚构试验分别占用资源。', [
        ('知识点够开一项，种植地和裁缝台都能学。你先要哪一个？', 'REIGN PCPLAY',
         [('先开种植地，我想给院子留一块自己照看的角落', 'h'), ('先开裁缝台，想穿一身自己选的外观', 'a')]),
        ('升级拿到属性点。你现在常嫌背包重，扫帚又飞不远，先加哪个数值？', 'STAT PCPLAY POOLS',
         [('先加负重，回家可以少跑一趟', 'y'), ('先加魔力，想在空中多逛一截', 'w')]),
        ('带回一种刚见到的魔法精华。你先在法术页试试新搭配，还是把精华分好收起来？', 'REIGN PCPLAY',
         [('先试新搭配，很想知道它能做出什么变化', 'i'), ('进柜整理，想知道下次还能从哪一格找到', 'y')]),
    ]),
    ('刚搬进魔法房子', '三个备选关注房屋内用途、工坊规划和外观。', [
        ('城堡框架搭完，只够布置一个房间。你先摆工作台和柜子，还是先放桌椅布置大厅？', 'DECOR FULL PCPLAY',
         [('先把工坊做顺手，回来能立刻收材料', 'y'), ('先布置大厅，想让这地方看着真能住', 'h')]),
        ('家里有工作台，材料还够做一项。你想做飞行扫帚，还是给工坊添一个储物柜？', 'PCPLAY PC FULL',
         [('做扫帚，打算把没飞过的地方看一遍', 'w'), ('添柜子，出门前找材料不用翻一堆东西', 'y')]),
        ('解锁大理石件以后，你先换城堡最显眼的一块，还是多攒几组再整面改？', 'DECOR PCPLAY',
         [('先换一块，想立刻看出样子有啥不同', 'a'), ('先攒材料，等下次能一次把整面做完', 'q')]),
    ]),
    ('院子多了种植地', '用游戏内选择处理多个相邻生产环节。', [
        ('种植地还空着一半，背包里有两种游戏种子。你想种满一种，还是一边各留几个格？', 'FULL REIGN',
         [('先种一种，我想把常用材料一次备齐', 'y'), ('各种一半，想看看这两种长出来有没有差别', 'i')]),
        ('普通地块刚种下，肥沃地块也解锁了。你先等这批成熟，还是加一块快地单独试？', 'FERTILE FULL',
         [('先让这一批长完，顺手看熟现有的进度', 'g'), ('单开一块，想看看两块地的进度差多少', 'f')]),
        ('种植地显示有熟成的材料，烹饪页也有新做法。你先去整片收完，还是先用手头的试一道？', 'FULL REIGN',
         [('先收完整片再回屋，箱子里能备起下一批', 'y'), ('先试一道，看做出来的东西有什么游戏效果', 'i')]),
    ]),
    ('伊格诺斯这一趟怎么逛', '以传送塔、地图图标和复原池等游戏标记设问。', [
        ('路过一座没开的传送塔，远处还有山脊没看过。你先开塔，还是继续骑扫帚往前？', 'PCPLAY INTRO MAP',
         [('先开塔，以后想从这里出门就省一次折返', 'y'), ('继续飞，难得看见一条没去过的山脊', 'w')]),
        ('从 Raincourt 出发前，镇里能回魔力，地图上也有个刚标出的地方。你会先停一下吗？', 'INTRO POOLS PCPLAY',
         [('先等魔力回满，把这一趟准备好', 'q'), ('直接去新标记，这会儿最想看看那里是什么', 'w')]),
        ('在野外看见发蓝光的魔法巨石。你会先靠近看它的状态提示，还是沿原路去找任务标记？', 'PCPLAY MAP INTRO',
         [('先看巨石，想弄懂这块东西为什么发光', 'p'), ('先到任务点，路边的事回去还有机会', 'q')]),
    ]),
    ('怎么带自己的伙伴', '虚构伙伴中的出行方式、安置及外观分别处理。', [
        ('刚给能飞的游戏伙伴配好鞍，扫帚也在包里。去看伊格诺斯，你现在想用哪个？', 'TAME PC MAP',
         [('骑新伙伴，我想看它在空中飞起来的样子', 'r'), ('骑扫帚，习惯了这个手感，能专心看地图', 't')]),
        ('随从箱已经通电，一只常带的伙伴快到驯养时限。你会先收起它，还是顺路带它走这一小趟？', 'SOUL PCPLAY',
         [('先收起来，想让它下次回来还能接着用', 'g'), ('先让它同行，这条路想跟熟伙伴一起走', 'r')]),
        ('衣服和游戏伙伴都能染色。想让新颜色先出现在谁身上？', 'DYE LOOK PC',
         [('先染衣服，想凑出一身能认出来的配色', 'a'), ('先染伙伴，这只从远处也得认得出来', 'r')]),
    ]),
    ('做任务还是折回', '早期 NPC、阶段任务和通关后的自由进度。', [
        ('Eastreach 的新手委托只差交出最后一项材料。你会先回 NPC 身边，还是带着材料回工坊扩建？', 'INTRO REIGN PCPLAY',
         [('先交委托，想知道下一段会把我指到哪', 'q'), ('先扩建，已经在脑子里想好工坊该摆什么', 'y')]),
        ('主线开始把你往下一片区域带，地图上也刚出现支线标记。现在你先去哪里？', 'DYE PCPLAY MAP',
         [('沿主线走，想看看学徒后来的故事', 's'), ('拐去支线，新标记在附近就想弄清楚', 'w')]),
        ('从旧档回到主菜单时，朋友说私服已经有 House 了。你今天想进他们的世界，还是继续单人档？', 'SERV STAT HOUSE SOLO',
         [('进朋友的世界，想一起看大家怎么住', 'o'), ('继续自己的单人档，现有的院子快完工了', 'g')]),
    ]),
    ('带回来的一包东西怎么管', '用魔法存储分区、材料去向和物件新用途。', [
        ('扫帚飞了一趟回来，带了一包杂物。你想马上补进柜子，还是先看看哪些能让知识树解锁有用处？', 'FULL REIGN PCPLAY',
         [('先归柜，顺手把魔法精华和建筑材料分开', 'y'), ('先看知识树，想围绕刚发现的材料想下一步', 'b')]),
        ('看到木地板旁堆着闲置材料。你会先用它加一间储藏室，还是先摆几件家具看看配不配？', 'DECOR PCPLAY',
         [('建储藏室，进门第一站就能放完东西', 'y'), ('试摆家具，先决定想把房间弄成什么样', 'a')]),
        ('游戏伙伴的物品栏里多了东西。你会先拿去试手里的配方，还是给伙伴产物专留个柜子？', 'DYE FULL REIGN',
         [('拿去试，想看之前没做过的东西长什么样', 'i'), ('给它留柜子，过几趟能看出都带来了什么', 'c')]),
    ]),
    ('再想起初到伊格诺斯', '把起点任务、角色造型、地图景象拆开。', [
        ('第一次在 Heathclyffe 开档，你更记得 NPC 给的头一份委托，还是出镇后忽然变宽的视野？', 'INTRO MAP PCPLAY',
         [('第一份委托，我从那里才觉得有了方向', 'q'), ('站在镇外看见另一块地，立刻想自己找路', 'w')]),
        ('用滑杆捏过魔法学徒后，你更记得调出来的脸，还是带着这个人出门时像走进了自己的故事？', 'LOOK SOLO STAT',
         [('脸和发型最后终于搭起来，看着很顺眼', 'a'), ('第一次走出城门，那个人像真的替我开始冒险', 'r')]),
        ('地图第一次开出能传来传去的路线后，你最记得一个个点亮图标，还是不用再原路折返？', 'PCPLAY INTRO MAP',
         [('刚点亮的塔把世界接起来，很有进度感', 'c'), ('出门和回来变顺手，能把时间用在想做的事上', 'y')]),
    ]),
    ('最留恋城堡里的什么', '保留魔法经营、自定义外观和多人共同投入的区别。', [
        ('再看自己的城堡，你更高兴第一间工坊终于有了，还是后面一点点摆出的大厅样子？', 'DECOR FULL PCPLAY',
         [('工坊能用了，往后做东西总算不用到处翻', 'y'), ('大厅，看见家具摆齐有种终于搬进来的感觉', 'h')]),
        ('从普通地块换到肥沃种植地后，你最想记住长势的变化，还是种下的几种材料终于都能用？', 'FERTILE REIGN FULL',
         [('可以看出两批的速度差，改造马上有成效', 'f'), ('那几种一直想收的材料，最后终于排齐了', 'c')]),
        ('曾在朋友的 House 里一起布置过房间。你想起的是大家当时的交流，还是各人留下的摆设？', 'HOUSE DECOR SERV',
         [('大家边说边改，光商量怎么放也挺好玩', 'o'), ('各人的摆设留在原位，房间一眼就能认出来', 'a')]),
    ]),
    ('还想再试一种魔法安排', '让施术试验、角色成长和伙伴出行各有落点。', [
        ('在法术页尝试过多种精华后，你更记得新效果刚跳出来，还是把常用的配置慢慢定下来？', 'REIGN PCPLAY',
         [('没想到会变成那样，看到新效果就想再试', 'i'), ('一套用起来顺手的配置，后来每次都按它准备', 'b')]),
        ('学会骑扫帚之后，你最先记住的是从空中认出老地方，还是给自己留出魔力飞回家？', 'MAP POOLS PCPLAY',
         [('从空中认地形，原来走过的陆路是那个样子', 'w'), ('能估算这一趟够不够，来回比以前从容', 'q')]),
        ('伙伴渐渐有了等级，又会在栏里留下材料。最让你高兴的是它跟了你很久，还是它让工坊多了一条来源？', 'TAME DYE PC',
         [('一直带同一只，后来看到它等级也一起涨了', 'g'), ('工坊多了些东西，回家终于能配一种新做法', 'b')]),
    ]),
    ('还会从哪个入口回去', '用原档进度、自定义档和社交记忆结束。', [
        ('玩过自定义单人档以后，你更怀念自由加快建造的感觉，还是慢慢开出每级知识点的过程？', 'SOLO SERV PCPLAY',
         [('想盖什么能快一点动手，手里一直有项目', 'i'), ('每升一级真得选一下，后来很记得自己的取舍', 'g')]),
        ('给衣服和伙伴上过色后，哪套样子更能让你认出这是自己的档？', 'DYE LOOK',
         [('看起来就像自己设想的那身学徒装', 'a'), ('飞远了还能认出的那只彩色伙伴', 'r')]),
        ('伊格诺斯玩到中后期后，你更乐意回忆找新任务的日子，还是从原来很小的屋子一路改出城堡？', 'DYE PC DECOR',
         [('一路遇到 NPC 和新地方，不少委托还记得', 's'), ('房子一间一间变大，回头看很有变化', 'g')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Citadel: Forged with Fire 的伊格诺斯单人存档或 PC 私人服务器经历作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.citadel-forged-with-fire', '堡垒：火焰之炼', ['steam-487120'],
    'Blue Isle Steam Windows 正式本体（2019-11-01 正式发布，2021-03-17 public 6394331，含免费内容更新）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('简中常用名《堡垒：火焰之炼》，Steam 繁中商店资料写《城塞：火焰之煉》。',
           '默认题可凭单人存档回答，个别换题使用已体验的私人服务器 House。',
           '官方于 2023 年移除一部分公共服务器并说明继续在单人或私人服务器游玩。题目无需公共服务器。'),
)]
