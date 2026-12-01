from question_authoring import SIGNALS, pack


PREFIX = 'PP291860'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', 'The Behemoth 的 Pit People 官网', 'https://pitpeople.com/game/', 'developer', '正式本体、奇幻角色、旁白、单人和双人。', '仅使用 Steam 正式实装功能。'),
    reference('STORE', 'Steam 简中官方说明', 'https://store.steampowered.com/app/291860/?l=schinese', 'developer', 'Windows、合作、狂野角色、永久死亡和物品解锁。', '永久死亡问题限主动选择该模式。'),
    reference('BUILD', 'Steam Windows 正式公开构建 3938722', 'https://steamdb.info/app/291860/depots/', 'store_build_history', '2019-06-24 默认公开版本。', '不使用 Beta 或规划中的 Update 8。'),
    reference('FULL', 'The Behemoth 正式发行详细公告', 'https://blog.thebehemoth.com/2018/03/02/pit-people-official-release-out-now/', 'developer', '完整故事、马车和储物柜、王子支线与每日挑战。', '不把后续活动当成存量玩法。'),
    reference('PATCH', 'The Behemoth 正式 Update 7', 'https://blog.thebehemoth.com/2018/10/29/pit-people-update-7-pitlicious-has-arrived/', 'developer', '正常模式角色生涯、城市支线、普通地图和按房主推进。', '以正式 7b 后的版本为范围。'),
    reference('PROLOGUE', 'Neoseeker PC 开篇和霍雷肖家实录', 'https://www.neoseeker.com/pit-people/Walkthrough/Prologue', 'firsthand_gameplay', '霍雷肖、派普斯特雷拉、约瑟夫、家、英雄指定和海滩。', '不引用作战步骤。'),
    reference('BRIDGE', 'Neoseeker 桥边剧情和旅行日志实录', 'https://www.neoseeker.com/pit-people/Walkthrough/The_Bridgeside_Bandit_Gang', 'firsthand_gameplay', '蛋糕人 Gluten 入队、马车、五图、日志和角色图鉴。', '仅叙事和菜单。'),
    reference('RECRUIT', 'Neoseeker PC 招募和任务板实录', 'https://www.neoseeker.com/pit-people/Walkthrough/Recruit_a_Fighter', 'firsthand_gameplay', '第五、第六编队位和 Helmitor 城堡，任务板与待选物种。', '不用抓取步骤。'),
    reference('CITY', '城市、商店和角色菜单游戏记录', 'https://pitpeople.fandom.com/wiki/City', 'firsthand_gameplay', '马车商店、普通商店物件、补给、储物柜、角色自订与坑。', '不采用价格和活动状态。'),
    reference('TYPE', 'PC 正式物种表游戏记录', 'https://pitpeople.fandom.com/wiki/Units', 'firsthand_gameplay', '蛋糕人糖霜、蜘蛛骑座、彩虹马和机器人特征。', '只问虚构养成和队伍界面。'),
    reference('CAKE', '蛋糕人现行款式和糖霜实玩记录', 'https://pitpeople.fandom.com/wiki/Cupcake', 'firsthand_gameplay', '糖霜与配料外观、Gluten、无法用糖霜给机器人补血。', '不绑定百分比或固定数值。'),
    reference('COSMETIC', 'The Behemoth 外观设计视频', 'https://www.youtube.com/watch?v=gfv6pRJI-6U', 'developer', '蛋糕糖霜和彩虹马鬃毛等进入本体的用品。', '由正式物品记录交叉确认。'),
    reference('HORSE', 'Steam PC 各物种和外观实玩', 'https://steamcommunity.com/sharedfiles/filedetails/?id=856779275', 'firsthand_gameplay', 'Rainbow Horse 和独角兽指同类，鬃毛和外观栏、机器人与蜘蛛。', '仅稳定的正规物种和外观。'),
    reference('QUESTS', 'PC 城市任务板实录', 'https://www.neoseeker.com/pit-people/Side-Quests/Quest_Board_Side-Quests', 'firsthand_gameplay', '送信连环支线、哈里侦探和红丝绒。', '不引用打斗。'),
    reference('NUEVA', 'PC 新西班牙地图支线实录', 'https://www.neoseeker.com/pit-people/Side-Quests/Nueva_Espana_Side-Quests', 'firsthand_gameplay', '牛奶投递、宝宝球赛、沙滩任务和新西班牙地点。', '只问奇幻支线目标和选路。'),
    reference('FUTURE', 'PC Reclutelona 支线实录', 'https://www.neoseeker.com/pit-people/Side-Quests/Reclutelona_Side-Quests', 'firsthand_gameplay', 'Yoratio 对话、未来跳转。', '仅文字与场景。'),
    reference('ENDING', '官方正式版结局后的主线回环', 'https://store.steampowered.com/news/posts/?appids=291860&enddate=1520971214&feed=steam_community_announcements', 'developer', '正式通关后回到 Pipistrella 的复仇并能重玩。', '不用抢先体验阶段的进度错误。'),
    reference('MAPS', 'PC 世界地图、秘密和任务记录', 'https://www.neoseeker.com/pit-people/walkthrough', 'firsthand_gameplay', '五张地图、隐藏开关、主线及城市和世界支线。', '不涉及掩藏或入侵技术。'),
]


SLOTS = [
    ('霍雷肖家里怎么组队', '通过开篇岗位、角色与花金币的先后区分习惯。', [
        ('桥边带回蛋糕人 Gluten 后，你先回霍雷肖家给他排个位置，还是先翻刚解锁的旅行日志？', 'BRIDGE RECRUIT CAKE',
         [('先排队伍，想试试糖霜补血这套玩法', 'b'), ('先翻日志，想看看它怎么记这种怪伙伴', 'c')]),
        ('在霍雷肖家能指定英雄。你保留霍雷肖，还是试试把英雄标记给派普斯特雷拉？', 'PROLOGUE CITY',
         [('留霍雷肖，习惯让这个蓝莓农夫带队', 'r'), ('换派普斯特雷拉，想试出一套新的小队组合', 'i')]),
        ('第六格还没开，金币也能花在城里商店。你先花在扩编上，还是再攒一攒买喜欢的东西？', 'RECRUIT CITY',
         [('先扩编，想早点凑齐去下一章的人', 'q'), ('留着买东西，看中的外观想先带回家', 'c')]),
    ]),
    ('马车里装哪些补给', '在游戏内商店、储物柜和地图耗材之间选择。', [
        ('车上只剩一份补给的空位。下一趟想逛远些，你放治疗营还是氮气？', 'CITY FULL',
         [('放治疗营，想用同一队多逛一会儿', 'g'), ('放氮气，想试试车开快些能多看到哪儿', 'w')]),
        ('回城补给时，你会先从储物柜取上回留下的，还是到马车店添一件新的？', 'FULL CITY',
         [('先取库存，想把买过的东西都用起来', 'y'), ('先买新的，想按今天去的地图换一套', 'b')]),
        ('马车店的金币只够买招募道具或补给。你准备去见没收过的物种时怎么花？', 'CITY RECRUIT MAPS',
         [('买招募道具，今天就是想添个不同的伙伴', 'c'), ('先补给，想把这趟图上几件事都做完', 'q')]),
    ]),
    ('挑奇幻队友的办法', '在蛋糕人、彩虹马、蜘蛛等游戏物种之间做选择。', [
        ('回城换阵容，只剩一格。你留会撒糖霜的蛋糕人，还是放刚入队的彩虹独角兽？', 'CAKE TYPE HORSE',
         [('留蛋糕人，我更想照顾一路带着的伙伴', 'g'), ('放独角兽，想试以前没碰过的物种', 'i')]),
        ('准备带机器人出城。糖霜补不了它，你会保留蛋糕人照顾别的队友，还是换人重配？', 'CAKE TYPE CITY',
         [('留蛋糕人，队里还有别的人喜欢吃这套', 'g'), ('换人，想顺着机器人的特性另配一队', 'b')]),
        ('蜘蛛能载小个子伙伴。队里正好有蛋糕人，你想把这两位编在一起，还是各自配到不同队？', 'TYPE HORSE CITY',
         [('编一起，想看看这个怪组合能不能合得来', 'b'), ('拆开，我想分别试它们和哪些伙伴合得来', 'i')]),
    ]),
    ('出城前看哪件任务', '用真实早期地点与正式地图选择故事或支线。', [
        ('使者刚给了海滩差事，霍雷肖家也能换英雄了。你先出城见索菲娅，还是回屋试一队新搭配？', 'PROLOGUE BRIDGE CITY',
         [('先去海滩，想看这个新面孔怎么进队', 's'), ('先回屋，想试试把英雄标志换个人', 'b')]),
        ('解锁全队后，任务板开了 Helmitor 城堡，也有支线。你这次先去哪里？', 'RECRUIT QUESTS',
         [('先去城堡，想看看接下来的主线', 's'), ('先接一件支线，想看看城外还有什么怪事', 'w')]),
        ('任务板上有送信的连环支线，地图上也能遇到零散差事。今天你先接哪一种？', 'QUESTS MAPS',
         [('接送信，想看同一件事在几个人之间怎么传', 's'), ('直接出城，想先做路上碰上的事', 'w')]),
    ]),
    ('长得像谁由你定', '从造型与装备的不同用途辨别收藏和角色表现。', [
        ('给 Gluten 换造型，只改一处的话，你先换糖霜口味，还是先给头顶加个装饰？', 'CAKE COSMETIC',
         [('换糖霜，我想先让整只蛋糕的颜色变掉', 'a'), ('加配料，想保留原来的脸和颜色', 'r')]),
        ('彩虹独角兽的鬃毛解锁了新款。你给它选队伍同色的，还是挑最跳的一款？', 'COSMETIC HORSE',
         [('选同色，我喜欢整队像是一起出门的', 'a'), ('选最跳的，就想让这匹马一眼认得出来', 'i')]),
        ('城里商店亮着几件装备，霍雷肖家也能给队友换上旧收藏。你先去逛货还是先改现有队伍？', 'CITY COSMETIC STORE',
         [('先逛，只想看看有没有哪件自己还没收过', 'c'), ('先改，想把原来的收藏配成一套新造型', 'a')]),
    ]),
    ('世界地图上往哪拐', '用有名字的地图支线检视探索、生活和问题偏好。', [
        ('新西班牙有给大宝宝送牛奶的差事，也有宝宝球赛。今天你想先做哪个？', 'NUEVA BRIDGE',
         [('去送牛奶，想看看谁会住在地图那头', 'w'), ('去打球，想试试这次怎么记分', 'i')]),
        ('碰见 Yoratio，眼前能进他的未来故事。你先跟过去，还是去找这张图上漏掉的秘密开关？', 'FUTURE MAPS PATCH',
         [('进未来，想看看熟悉的人到了那里会变成什么样', 's'), ('找开关，想把今天这张图再查一遍', 'p')]),
        ('日志既记着走过的区域，也列着没完的事。上车后你找没去过的地方，还是跟任务标记走？', 'BRIDGE PATCH MAPS',
         [('去陌生地方，想看看日志还差哪些区域', 'w'), ('顺标记去，这回先把接过的事办完', 'q')]),
    ]),
    ('和朋友怎么玩这一个晚上', '从房主进度、任务与双人模式中观察协作。', [
        ('朋友来玩剧情，进度跟房主走。你开自己的下一章，还是到朋友的存档陪他补前一段？', 'PATCH STORE',
         [('开自己的，想和他一起看我还没看到的剧情', 's'), ('去他那边，想陪他把落下的一段补上', 'o')]),
        ('两个人已到城里。你想一起出门接任务，还是进深坑试试双人挑战？', 'FULL STORE CITY',
         [('一起出门，想听他一路遇见怪东西的反应', 'o'), ('双人挑战，想看换阵容后这次能撑几轮', 'k')]),
        ('本地双人时，任务板还有一条只完成了一半。你们要补到两人都打勾，还是去开另一条？', 'PATCH QUESTS',
         [('补到都打勾，想把两个人的进度对齐', 'q'), ('换一条，想一起看谁都没看过的事', 'o')]),
    ]),
    ('从城里多带走什么', '用档案、商店和模式设定区分收集与冒险。', [
        ('回家能看角色生涯。你先翻队里一直带着的人，还是去商店看看有没有没收过的新东西？', 'PATCH CITY',
         [('翻生涯，想看看这个伙伴一路跟了我多久', 'r'), ('逛商店，今天想把没见过的物件带回去', 'c')]),
        ('开新档时能开永久死亡。你想把老队友慢慢养起来，还是试着玩一局成员会永久离队的存档？', 'STORE SITE BUILD',
         [('普通模式，我想一直留着熟面孔', 'g'), ('永久死亡，想看看少了谁以后我还会怎么组队', 'i')]),
        ('牛奶差事办完回城，任务板还有哈里侦探的故事，深坑也可以开。你先去哪边？', 'QUESTS NUEVA FULL',
         [('去找哈里，想认识红丝绒和这位怪侦探', 's'), ('进深坑，想看看这支队伍能拿多少分', 'k')]),
    ]),
    ('故事里想留下谁', '回顾从蓝莓农夫到怪伙伴的个人记忆。', [
        ('从蓝莓农场一路到城里，你先想起霍雷肖原来过的日子，还是那个总插话的旁白？', 'SITE PROLOGUE BRIDGE',
         [('想起农场，最想知道霍雷肖后来还在意什么', 'r'), ('想起旁白，每次他插话戏都变了个味儿', 's')]),
        ('主线打完回到派普斯特雷拉的复仇时，你更想用老队伍重看，还是换上后面认识的人？', 'ENDING PROLOGUE CITY',
         [('留老队伍，想回看这几个人当时怎么想', 's'), ('换后来认识的人，想看看同一段玩起来有什么变化', 'i')]),
        ('在桥边第一次带回蛋糕人后，记得最清的是终于多了一个怪伙伴，还是后来发现它会拿糖霜补血？', 'BRIDGE CAKE',
         [('记得带回去，那天我们的队伍终于有自己的样子', 'r'), ('记得糖霜，第一次知道还能这么配队', 'b')]),
    ]),
    ('城市里的记忆', '回顾商店、角色记录和换装细节。', [
        ('城里玩久了，最后最让你想再打开的是角色生涯记录，还是商店里刷新出来的小物件？', 'PATCH CITY',
         [('看记录，有几张老面孔我一直记得怎么来的', 'r'), ('看小物件，总想知道下一次会不会出没见过的', 'c')]),
        ('一队里既有彩虹马也有机器人。回想起来，你先记得这队长得古怪，还是角色搭在一起的手感？', 'TYPE HORSE COSMETIC',
         [('记得样子，摆到同一排的那一刻就很好笑', 'a'), ('记得手感，我还想再试几种混搭法', 'b')]),
        ('回头看 Gluten 的糖霜和配料，你还想留着第一次那一套，还是把漏掉的款式补回来？', 'CAKE COSMETIC',
         [('留第一套，那是我最熟的那个蛋糕人', 'r'), ('找缺款，想看看没拿到的还能搭成什么', 'c')]),
    ]),
    ('马车最想再停在哪', '用世界支线、开图和相遇回顾探索风格。', [
        ('新西班牙的牛奶送到后，你最记得沼泽里的大宝宝，还是开马车绕过几片陌生地方？', 'NUEVA BRIDGE',
         [('记得大宝宝，那趟像串门一样怪好玩', 's'), ('记得绕路，我从来不会一出城就只跟标记', 'w')]),
        ('做完 Yoratio 的未来支线，你更惦记它怎么解释未来，还是这张地图还藏着多少秘密开关？', 'FUTURE MAPS',
         [('想故事，突然跳到未来让我想回去再看一次', 's'), ('想开关，我还没把那张图逛全', 'c')]),
        ('日志上看到你开过的五张大地图。你更想翻回最早一张看看细节，还是找完成度少的一张接着逛？', 'BRIDGE MAPS PATCH',
         [('翻老图，还记得第一次从霍雷肖家附近出发', 'h'), ('去没逛全的，想再点亮一些没亮过的格子', 'w')]),
    ]),
    ('玩过不同模式之后', '回顾双人、深坑成长和当时的选择。', [
        ('双人在深坑玩完一轮后，你还想和原搭档继续攒分，还是拉他回城接没做过的古怪任务？', 'FULL CITY PATCH',
         [('再攒分，想看看两个人能不能把成绩往上挪', 'k'), ('接任务，想知道他会笑哪段对话', 'o')]),
        ('看完永久死亡档的纪念记录，你最想保留老伙伴的那页，还是回普通档把没试过的队伍配起来？', 'STORE PATCH',
         [('留那页，那是这支队一路怎么走的记录', 'r'), ('配新队，想让几个没一起上过的人见个面', 'i')]),
        ('任务板终于勾齐时，你先想起两个人一起走过的错路，还是那些后来才发现的小任务？', 'PATCH QUESTS MAPS',
         [('记得一起走错，我更怀念同伴在车上的反应', 'o'), ('记得漏网的任务，补齐以后日志才有圆满的感觉', 'c')]),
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
            'interpretation_boundary': '按 Windows Steam 正式 Pit People 的奇幻成员、任务、马车和模式菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.pit-people', 'Pit People（坑人）', ['steam-291860'],
    'Steam Windows 正式本体（已实装 Update 7b，public 3938722）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 291860，正式 public 3938722（2019-06-24）。',
           '本体故事、城市、收集、地图和已发布模式；中文别名为玩家通称。',
           '不以抢先体验、异游戏联动物件或路线图上 Update 8 为题。'),
)]
