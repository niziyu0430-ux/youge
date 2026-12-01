"""Original Windows questions for Test Drive Unlimited Solar Crown."""

from question_authoring import SIGNALS


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'TDUSC_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中商品页与第七赛季中段横幅',
           'https://store.steampowered.com/app/1249970/Test_Drive_Unlimited_Solar_Crown/?l=schinese',
           '原生 Windows 本体，有简中界面、配音与字幕；首发地图是香港岛。',
           '线上环境需连接服务，标准版与 Silver、Gold 扩展分列。', 'official_store'),
    source('NAME', 'HORI 简中 PC 游戏兼容表', 'https://www.horigames.com/uploadfile/file/20250219/1739942066273251.pdf',
           '正式销售的 PC 配件兼容表以《无限试驾：太阳王冠》对应 Test Drive Unlimited Solar Crown。',
           '只作为实用简中称呼来源，不采纳硬件操作内容。', 'official_product'),
    source('LAUNCH', 'Nacon 本体发售公告',
           'https://corporate.nacongaming.com/wp-content/uploads/2024/09/PR_TDUSC_EN.pdf',
           '本体汇聚香港岛探索、车行、车辆外观工坊、Streets 与 Sharps 两个俱乐部。',
           '阵营定位为游戏虚构社交主题。'),
    source('IBIZA', '第 2 赛季正式发售公告',
           'https://steamcommunity.com/games/1249970/announcements/detail/546721329464737830',
           '伊维萨城及周边、第 2 赛季专属俱乐部进度和照片图库已经向用户开放。',
           '仅采用已开放城区，不扩大为全岛或续作伊维萨。'),
    source('CITY', '第 2 赛季开发说明 · 伊维萨中心与两岛',
           'https://store.steampowered.com/news/app/1249970/view/517447479138976490',
           '伊维萨城可利用 Selene 总部查找本地设施，城市和近郊与香港岛可分别探索。',
           '题面不指定现实路线。'),
    source('SOLO', '第 3 赛季正式补丁 · 单人房、难度和暂停',
           'https://store.steampowered.com/news/posts/?appids=1249970&enddate=1742380144&feed=steam_community_announcements',
           '第 3 赛季上线 Solo、AI 难度、暂停、交车委托、导航赛和车牌个性化。',
           'Solo 是联网客户端功能；只描述单人房和设置。'),
    source('CONTRACT', '第 3 赛季官方细节 · 交车委托与单人暂停菜单',
           'https://store.steampowered.com/news/posts/?appids=1249970&enddate=1745338353&feed=steam_community_announcements',
           '官方举例了 Ryan Wilder 的电影片场 Urus、Agera RS 车行委托，单人暂停可重开、退出。',
           '委托轮换，问题可以替换，只对过去本人遇过或当前面板可选的内容成立。'),
    source('TAXI', '第 5 赛季上市公告 · 出租车合同',
           'https://store.steampowered.com/news/posts/?appids=1249970&enddate=1762801413&feed=steam_community_announcements',
           '第 5 赛季引入含顾客语音互动和合同反馈的出租车任务。',
           '只使用虚构乘客对话、合同和结算，保留轮换条件。'),
    source('PHOTO', '官方公告 · 照片模式、图库及合同面板修订',
           'https://steamcommunity.com/app/1249970/?l=english',
           '第 7 赛季更新地图显示、工作坊预览、删图确认；更新说明也记录照片模式可隐藏交通。',
           '仅用游戏照片菜单；不要求发布、参赛或付费。'),
    source('S7', '第 7 赛季正式补丁 · 车行、活动和自定义',
           'https://store.steampowered.com/news/app/1249970/view/683012290458419240',
           '增加亚洲车行 Mazda ɛ̃fini RX-7、香港地标、挑战页及支持车型的尾翼外观选项。',
           '只用普通车行和已实装道具，完全避开通行证具体奖励和联动物品。'),
    source('VIEW', 'Nacon 第 7 赛季中段 · 新旧车外镜头切换',
           'https://steamcommunity.com/app/1249970/announcements/',
           '2026 年 11 月中段更新加入新的追车镜头，设置仍可换回旧版。',
           '只问游戏画面；该题没有要求现实驾驶或临时联动资格。'),
    source('OFFLINE', 'Nacon 2026 年 5 月公开说明 · 离线仍处计划',
           'https://steamcommunity.com/app/1249970/announcements/?l=portuguese',
           '开发商宣布开始规划离线功能，已上线的 Solo 不推出离线承诺。',
           '截至核对时仅以已连接的 PC 正式客户端为问卷范围。'),
]


# Each row is a separate scene. Options pair the player's words with an existing signal.
GROUPS = [
    ('进地图后先去哪', '让已解锁地点和目的地争取同一段空闲。', [
        ('香港岛地标与车行', '香港岛地图有个没去过的地标，车行也有辆想看的车。今晚先去哪？',
         [('去地标，想知道游戏把这里做成什么样', 'i'), ('去车行，先把那辆车从展厅里认清楚', 'a')], 'LAUNCH S7'),
        ('伊维萨城与近郊', '刚解锁伊维萨城。先看街区里的 Selene 总部，还是看地图上通往近郊的新地段？',
         [('看总部，先认几个以后会常用的地方', 'y'), ('看近郊，想知道地图边上有什么', 'i')], 'IBIZA CITY'),
        ('两岛地图切换', '香港岛还留着几个没看过的地标，伊维萨那边也想再逛。只有一小会儿，你选哪张图？',
         [('留在香港，把刚才看到的地方补完', 'f'), ('切到伊维萨，今天想看换岛后的样子', 'i')], 'IBIZA LAUNCH S7'),
    ]),
    ('车行里先看哪项', '同一次车行停留中选择信息、展示或熟悉度。', [
        ('亚洲车行的 RX-7', '亚洲车行有第七赛季加入的 RX-7。你会先打开资料卡，还是多看几眼展台上的车？',
         [('先打开资料卡，看看这台在游戏里归哪类', 'navigation_information_review'), ('先看车，看轮廓和车色合不合眼', 'a')], 'S7 PHOTO'),
        ('会不会看下一家', '香港岛这家车行有你熟悉的车。还想看另一家车行时，你会先把这里的车看完，还是直接换一家？',
         [('看完这一家，把想比较的先记住', 'y'), ('换一家，想先看看展车完全不同的地方', 'i')], 'LAUNCH STORE'),
        ('Selene 的陈列', '在伊维萨总部走到车行，你会再看看上次惦记的那台，还是留点时间找一台之前没注意的？',
         [('回到上次那台，想看看今天还会不会喜欢', 't'), ('看没注意过的，没准有新发现', 'i')], 'IBIZA CITY'),
    ]),
    ('给车或角色换什么', '把两种清楚可见的游戏外观选择放在一起。', [
        ('适用车辆的尾翼预览', '工坊这辆车能去掉原厂尾翼。你想先看无尾翼的轮廓，还是保留现在这个样子走出工坊？',
         [('先试预览，想看看车尾少一块是什么感觉', 'creative_edit_trial'), ('保留现状，现在这眼就认得出来', 'a')], 'S7 PHOTO'),
        ('俱乐部车牌', '俱乐部商店能挑车牌边框和现成字样。你会先选一款跟车搭的边框，还是先从字样里挑最像自己的？',
         [('先看边框，想连车漆一起搭好', 'a'), ('先选字样，想留个自己认得出的记号', 'h')], 'SOLO CONTRACT'),
        ('衣服和车分别能改', '伊维萨逛完总部，你还想换一次形象。是进服饰店看看，还是进工坊给车做个新外观？',
         [('先挑衣服，想让角色露面时有点变化', 'h'), ('先看车的外观，之后用照片看成品', 'creative_edit_trial')], 'CITY CONTRACT LAUNCH'),
    ]),
    ('联网单人房里先做哪件事', '在当前版本实际开放的单人菜单作取舍。', [
        ('单人 AI 难度', '今晚只够玩一场香港岛赛事。开单人房时，你会保留熟悉的 AI 难度，还是调一档看看名次怎么变？',
         [('保留难度，想和自己上一场直接比较', 't'), ('调一档，想知道游戏会给我什么结果', 'k')], 'LAUNCH SOLO CONTRACT'),
        ('伊维萨暂停重开或继续', '伊维萨的单人赛已暂停，菜单上能重开。开局有点乱，你会重来，还是把这场打到结算？',
         [('重来，想看看换一次开局会怎样', 't'), ('继续，今天想看这场现有的结果', 'f')], 'IBIZA SOLO CONTRACT'),
        ('单人房退赛或调整', '单人暂停菜单已经打开，你对画面有点不适应。会用这场先看下设置，还是退回地图换件事？',
         [('看看画面设置，再回这场感受一下', 'navigation_information_review'), ('退回地图，今晚先玩别的项目', 'pace_flexible')], 'SOLO CONTRACT VIEW'),
    ]),
    ('有合同与别的玩法同时亮起', '已见的合同卡片与其它活动争取同一段游戏时间。', [
        ('Ryan Wilder 电影片场交车', '地图刷到了 Ryan Wilder 的片场交车，旁边还有一场单人赛。先打开哪张卡？',
         [('看片场交车，想知道剧组为什么要这台 Urus', 's'), ('看单人赛，今晚就想比一场', 'k')], 'CONTRACT SOLO'),
        ('Agera RS 委托', '游戏里重逢 Agera RS 的车行交车委托。你想再接一次看结算，还是去豪华车行单纯看看展车？',
         [('接委托，想给上次的结果一个对照', 't'), ('看展车，今天更想慢慢看那辆车', 'a')], 'CONTRACT LAUNCH'),
        ('出租车或交车', '地图上同时有乘客合同和交车合同。你今天想看看虚拟乘客会聊什么，还是玩一次送到店里的委托？',
         [('选乘客，想听一段没听过的对话', 's'), ('选交车，喜欢从合同卡走到交付结果', 'f')], 'TAXI CONTRACT PHOTO'),
    ]),
    ('把屏幕调成自己想看的样子', '仅比较游戏画面和照片菜单的动作。', [
        ('新旧追车镜头', '第七赛季中段加了更近的追车镜头，设置里也能留旧版。你会花一点时间试新镜头，还是继续用熟的？',
         [('试试新的，想看看同一辆车多了哪些细节', 'creative_edit_trial'), ('先用熟的，今天想直接继续玩', 'pace_flexible')], 'VIEW STORE'),
        ('香港岛图库留车或留景', '图库里有两张游戏截图，一张能看清车身，另一张把香港岛的地标拍进去了。你先留哪张？',
         [('留看清车身的，像给车留了一张名片', 'a'), ('留地标那张，一看就记得去过哪儿', 'i')], 'PHOTO S7'),
        ('伊维萨的照片选题', '在伊维萨城打开拍照模式。你会先围着刚换的外观取景，还是把城里刚发现的背景多留一点？',
         [('先拍外观，想看新配色在外面长什么样', 'creative_edit_trial'), ('先找背景，想留个认得出这是伊维萨的角度', 'a')], 'IBIZA CITY PHOTO'),
    ]),
    ('一个活动页与地图选哪个', '只读当前开放的面板，避免依赖某个每日轮换。', [
        ('任务页与刚开的照片', '第七赛季的挑战页亮着，图库也刚留下今晚的第一张照片。你会继续挑活动，还是先把这组照片拍完？',
         [('挑活动，看看还能留下哪一份结果', 'f'), ('拍完这组，刚找到的景比较难得', 'creative_edit_trial')], 'S7 PHOTO'),
        ('伊维萨卡片与选点', '伊维萨地图有一张赛事卡，也有还没看过的街区。你会先打开赛事详情，还是先去看地图上那段空白？',
         [('打开赛事卡，先知道这一场是什么', 'navigation_information_review'), ('看看街区，今天想先找个地方逛', 'i')], 'IBIZA CITY S7'),
        ('香港地图和车队主页', '香港岛地图和俱乐部页面都能打开。回到游戏后，你会先看俱乐部这期目标，还是先决定在岛上去哪？',
         [('先看目标，想给这次游戏定个去处', 'y'), ('先看地图，看到哪儿想去就去哪儿', 'i')], 'LAUNCH S7'),
    ]),
    ('赛后只做一个收尾', '先决定玩下次还是补眼前的短任务。', [
        ('香港赛事结果和晚间照片', '香港岛单人赛才刚结算，你在赛前还看到个想拍的地标。今天最后一件事做什么？',
         [('回去拍照，免得下次就忘了是哪里', 'a'), ('再开刚才的赛事，想看成绩能不能稳一点', 't')], 'SOLO S7 PHOTO'),
        ('车牌完成后的记录', '新车牌已经装上。关游戏前，你想给这套搭配留张图，还是直接去看一场尚未尝试的单人赛？',
         [('拍张图，想把刚改好的样子留着', 'game_recording'), ('看单人赛，今晚还想开个没看过的项目', 'i')], 'SOLO CONTRACT PHOTO'),
        ('乘客合同与另一座岛', '一个出租车合同结算完，另一座岛的地图也开着。剩下一点时间，是先看刚才的合同结果，还是切岛？',
         [('看结果，想知道乘客对这段有什么反馈', 'management_status_review'), ('切岛，今晚还想看到另一边的样子', 'i')], 'TAXI IBIZA PHOTO'),
    ]),
    ('最记得哪里的样子', '复盘本人确实看过的虚拟地点。', [
        ('香港和伊维萨的首个落脚点', '两张图都玩过。回想第一次认出地名的那一刻，先想到香港岛地标，还是伊维萨的 Selene 总部？',
         [('香港岛地标，在游戏里一下就认出来了', 'a'), ('Selene 总部，到了那里才有换了地图的感觉', 'i')], 'LAUNCH IBIZA CITY'),
        ('最愿意留下的一张', '同一辆车在香港和伊维萨都拍过。更想翻回哪边的照片？',
         [('香港那张，拍到了想找很久的城市背景', 'f'), ('伊维萨那张，换了地方才想到那个角度', 'a')], 'IBIZA PHOTO'),
        ('没开赛事的一晚', '有一晚只在地图里逛过。你记得更清楚的是新找到的地标，还是后来走进的车行？',
         [('新地标，那一处和地图上想的不一样', 'i'), ('车行，记得当时哪辆车一眼就吸引我', 'a')], 'LAUNCH S7'),
    ]),
    ('哪一类合同留下故事', '回顾已经完成或看过的合同内容。', [
        ('Ryan Wilder 与车行员工', '片场送 Urus 和给车行交 Agera RS 都做过。哪一段在你脑子里更有画面？',
         [('片场，到了才知道角色和道具在做什么', 's'), ('车行，卡车、交付和员工接车串成了一趟', 'y')], 'CONTRACT'),
        ('出租车的对话与结算', '回想一单完成的出租车任务，你先想起乘客问了什么，还是任务最后给的反馈？',
         [('乘客的问题，想起当时我怎么接话', 's'), ('最后的反馈，最记得这单是怎么收尾的', 'f')], 'TAXI S7'),
        ('一张旁支委托卡片', '合同轮换时，有次你没点赛事，转去做了一个委托。那次最喜欢的是新人物，还是换了种结算方式？',
         [('新人物，游戏里多认识了一个人', 's'), ('结算方式，做的事和单人赛不一样', 'i')], 'TAXI CONTRACT SOLO'),
    ]),
    ('看得出来是自己那套', '回顾外观、镜头或照片选择如何被记住。', [
        ('原厂与自己选的轮廓', '工坊看过同一辆车的原厂尾翼和无尾翼画面。现在两张截图混在一起，你最想留哪一张？',
         [('留原厂，我看中的是那台车原来的轮廓', 'a'), ('留自己改过的，认得出那次做过的选择', 'creative_edit_trial')], 'S7 PHOTO'),
        ('游戏名片是车牌还是夹克', '你挑过俱乐部车牌，也配过角色衣服。如果只截一张图当游戏名片，想重点拍什么？',
         [('重点拍车牌，最容易认出我用过哪台车', 'h'), ('重点拍角色，衣服能看出我那阵子的偏好', 'a')], 'CONTRACT CITY PHOTO'),
        ('新镜头或旧镜头', '新旧追车镜头都试过。最想再看的那段，是新镜头里的车身细节，还是旧镜头里熟悉的全景？',
         [('车身细节，换过之后才注意到那些形状', 'i'), ('旧镜头全景，最像我一路玩下来的画面', 'a')], 'VIEW'),
    ]),
    ('回坑时最想先碰什么', '在已体验项目中回看自己的时间安排。', [
        ('回到赛后或合同完成之后', '上次一晚玩了单人赛，也交了台车。现在再打开，你最想先接着玩哪一种？',
         [('单人赛，想和自己记得的表现比较', 't'), ('交车，想再遇见一个不同的委托故事', 's')], 'SOLO CONTRACT'),
        ('同一赛事的第二种打开方式', '有场单人赛你暂停重开过。最愿意记下的是重开后拿到的结果，还是第一次那局发生的变化？',
         [('重开后的结果，改过之后想看有无区别', 't'), ('第一次的变化，那局后来发生了意外', 'i')], 'SOLO CONTRACT'),
        ('想记住一整晚还是一件事', '一晚从车行逛到图库，也做完一项地图任务。现在最想重温的是整段逛地图，还是任务完成的那一刻？',
         [('整段地图，记得自己怎么一路冒出新主意', 'i'), ('任务完成，最后那一下最容易想起来', 'f')], 'CITY S7 PHOTO'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TDUSCPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, evidence = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'TDUSC_{ref}' for ref in evidence.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅适用于题面所述内容在本人 PC 版本已体验或已开放时。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='tdusolarcrownpc', title='无限试驾：太阳王冠', game_ids=['steam-1249970'],
              scope='Windows 正式本体截至第七赛季中段，两岛已发布内容、联网单人、普通车行、车间、拍照和已体验合同。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 商品名保持英文，简中通称《无限试驾：太阳王冠》，误混《无限试驾2》须拦截。',
                               '香港岛首发、伊维萨城第 2 赛季、Solo 与交车第 3 赛季、出租车第 5 赛季、车外镜头第 7 赛季中期。',
                               '单人房需要联网，合同随面板轮换；当前未核实的线下模式、房屋、联动和限时奖励均不出现。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='无限试驾：太阳王冠 · PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
