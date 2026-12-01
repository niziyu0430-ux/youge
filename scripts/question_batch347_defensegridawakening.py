from question_authoring import SIGNALS, pack


PREFIX = 'DGA18500'
MANUAL = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/18500/manuals/manual_english.pdf?t=1721059385'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'Hidden Path 初代 Windows Steam 商品', 'https://store.steampowered.com/app/18500/Defense_Grid_The_Awakening/?l=schinese', 'developer', '原名、2008 Windows、本体同捆 Borderlands、131 篇简中评测。', '本体无官方中文界面，不含另购地图。'),
    reference('BUILD', 'Windows public 41074 与安装仓', 'https://steamdb.info/app/18500/depots/', 'store_build_history', '本篇正式默认构建和可选 DLC 18507。', '只按原生 Steam 初代规则。'),
    reference('MENU', 'Hidden Path 原生 PC 操作手册第 1–2 页', MANUAL + '#page=2', 'developer', '选关、解锁、排行榜、音量、实用提示、百科和字幕。', '好友排名仅在相应 Steam 连接可用时作为替换。'),
    reference('HUD', 'Hidden Path 初代地图与计分页', MANUAL + '#page=2', 'developer', '未用资源利息，绿黄红核心，结算按留存核心、资源和塔值。', '初代结束后计分，勿与二代混用。'),
    reference('CONTROLS', 'Hidden Path 初代控制与状态手册', MANUAL + '#page=3', 'developer', '三档镜头、回退检查点、停止后续玩、按住快进、空中路径图。', '只取 PC 内虚构界面。'),
    reference('MODES', 'Hidden Path 单人变体规则', MANUAL + '#page=13', 'developer', '初代困难故事、单核、万点、两万练习、限十塔、只用绿塔、Grinder。', '菜单实际显示随故事解锁而异。'),
    reference('PC', 'Steam Windows 原篇实玩', 'https://www.youtube.com/watch?v=B8buYCc0Utg', 'firsthand_gameplay', '原篇开场、角色台词、任务选页、奖牌、不同关的故事体验。', '按玩家实际体验。'),
    reference('MAPS', '初代二十关逐个实录', 'https://www.youtube.com/watch?v=YC9HULWtxnM', 'firsthand_gameplay', '第一关觉醒、评估威胁、远古研究、冰雪两关、Last Stand。', '只取关卡名、布景和结算。'),
    reference('CN', 'PC 中文玩家地图实录', 'https://gl.ali213.net/html/2010/11940.html', 'firsthand_gameplay', '用名防御阵型觉醒、初期关卡中文名、与边陲和复兴分开。', '玩家译名，不等于官方发行中文。'),
    reference('ACH', 'Steam 初代官方 PC 成就记录', 'https://steamcommunity.com/stats/18500/achievements/', 'developer', '提供原篇图章、挑战模式与奖牌的独立反馈。', '仅取标题中对应原版的成就。'),
    reference('BORDER', 'Steam PC 边陲本体附包安装记录', 'https://steamdb.info/app/18507/', 'store_build_history', 'Borderlands 是独立 DLC 18507，加入本体商品。', '属于免费可换情境，无扩展要求。'),
    reference('BORDERMAP', 'PC 边陲四关实玩记录', 'https://www.youtube.com/watch?v=tDzvLsmKbOE', 'firsthand_gameplay', '边陲头两张 Onslaught、Forge 及后两张 Entanglement、Infiltration。', '只引用录像开头的 Borderlands，后续其他 DLC 不收录。'),
    reference('BORDERCN', '中文 PC 边陲附包实录', 'https://gl.ali213.net/html/2011/22540.html', 'firsthand_gameplay', 'Borderlands 即玩家所说边陲，界面与奖牌。', '限随本体附带的四关。'),
]


SLOTS = [
    ('觉醒战役怎么推进', '按原篇特定关卡、解锁与自选节奏出题。', [
        ('刚过初代《评估威胁》。你接着去《远古研究》，还是留在《评估威胁》试刚亮起的挑战？', 'MENU MAPS CN',
         [('去《远古研究》，想知道旧基地里还有什么', 'w'), ('试刚开的挑战，想看看熟地图换规则是什么样', 'i')]),
        ('《漫长坡道》刚过，结果只有铜牌。你接着看《Out of Fuel》，还是回去再试一次？', 'MENU MAPS CN',
         [('继续故事，下一关想先看它怎么接', 's'), ('重打坡道，这一关想留个更满意的结果', 'p')]),
        ('附带的《边陲》已经能进。你先去看 Onslaught，还是回原篇的 Last Stand 补奖牌？', 'STORE BORDER BORDERMAP BORDERCN MAPS',
         [('去边陲，新的一组图还没看过', 'w'), ('回 Last Stand，原篇最后一张图想打好一点', 'p')]),
    ]),
    ('左上角的资源要不要现在用', '以初代结余利息、卖回和计分构造虚构预算取舍。', [
        ('初代故事关的资源留着会涨利息。够点一项升级了，你现在用掉，还是留到下一小段再决定？', 'HUD CONTROLS PC',
         [('现在用，想早点看到这笔资源起作用', 'g'), ('等一等，余额宽松些再做决定', 'y')]),
        ('卖掉一个暂时用不到的旧塔能退回部分资源。你先换回余额，还是留着这座塔把本局走完？', 'CONTROLS HUD',
         [('卖掉，现在拿回一点资源还能做别的事', 'r'), ('留着，已经花了的东西想继续用下去', 't')]),
        ('还没到拟好的结余目标，但这局快收尾了。你按原计划存着资源，还是用掉一笔看另一个升级？', 'HUD CONTROLS MAPS',
         [('继续存，想看看结算里留余额的效果', 'q'), ('花一点，想在这一局结束前试那项升级', 'i')]),
    ]),
    ('挑战页换哪一条规则', '使用初代确切的固定资源、塔等级和单核规则。', [
        ('旧图的万点资源和两万点练习都开了，两种都没有利息。你先打哪一个？', 'MODES MENU',
         [('万点，想知道少一半资源能不能收尾', 'k'), ('两万练习，想有余地把没试的选项都看看', 'i')]),
        ('同图能选限十塔，也能选只用绿塔。你先试数量被卡住，还是试所有塔都停在一级？', 'MODES MENU',
         [('限十塔，想试一下减少数量后怎么玩', 'r'), ('只用绿塔，想看看不升等级也能玩出什么', 'i')]),
        ('单核挑战已经亮了，旧图也能选更难的 Story Challenge。你今天先试哪一种？', 'MODES MENU',
         [('单核，我想试一局只盯这一枚的压力', 'k'), ('故事挑战，想看熟关换强度后的节奏', 'p')]),
    ]),
    ('回检查点还是把本局走完', '把游玩时间、核心状态和已存进度放在具体取舍。', [
        ('有几枚核心已经红了，其他的还能撑到结算。你先看这一局最后能得什么，还是回前一个检查点？', 'HUD CONTROLS MAPS',
         [('走到结算，想把这次结果留下来看看', 'a'), ('回检查点，想弄明白问题第一次出在哪', 'q')]),
        ('《Cold Storage》上次停在一半。今天你接原来的进度，还是重新开局看一遍开始那段？', 'CONTROLS MAPS',
         [('继续原档，那一半当时做得挺费劲', 't'), ('重新开始，间隔久了想重新认一下这张图', 'r')]),
        ('Grinder 的后几段还很长，自动存档已经过了几个点。现在你先退出留着进度，还是今天一口气玩完？', 'MODES CONTROLS ACH',
         [('先退出，想下次有整块时间再接着玩', 'y'), ('这次玩完，反复接档容易把节奏丢了', 'p')]),
    ]),
    ('在地图上先看哪个信息', '从三档镜头、波次提示与初代路径显示中做选择。', [
        ('《Flight Plan》开场出现了空中路线。你去开路径显示细看，还是先拉近镜头认这张图？', 'CONTROLS MAPS',
         [('开显示，想把出现的那条路线看清', 'q'), ('拉近看图，先认熟核心周围的景物', 'w')]),
        ('核心提示变黄，顶部波次也换了图标。你先看核心在哪里，还是先辨认下一波的提示？', 'HUD CONTROLS',
         [('找核心，想先知道刚才那一枚去哪了', 'r'), ('看下一波，我想先读懂上面新出现的图标', 'q')]),
        ('新图第一次进去，有三档镜头可选。你上最高一档先把图认全，还是留低处看这一带建筑？', 'CONTROLS MAPS CN',
         [('从高处先看全图，再慢慢往下看', 'b'), ('留低处，想看看为这个地方做的小细节', 'w')]),
    ]),
    ('结算这几页先翻哪里', '用初代结算数据页、个人奖牌和好友榜的真实选择。', [
        ('铜牌升成了银牌。你翻结算数据看剩余资源和核心，还是先回选关页继续下一关？', 'HUD MENU PC',
         [('先翻数据，想看和上一局差在什么地方', 'q'), ('回选关页，拿到更好的牌就可以往下玩了', 'g')]),
        ('两次通关都保住同样多的核心，分数却不同。你先翻留存资源，还是对一下两个结算里的塔值？', 'HUD PC',
         [('先看资源，想核对花剩那一栏差多少', 'r'), ('先看塔值，今天刚对建造菜单做过调整', 'q')]),
        ('Steam 好友也玩过这张挑战图。结算后你去同模式的好友榜看一眼，还是按自己的奖牌进度选下一局？', 'MENU HUD ACH',
         [('查下好友榜，想知道几个人分别做到哪一步', 'o'), ('先看自己的牌，这个图还有一项想做完', 'p')]),
    ]),
    ('听弗莱彻还是先整理显示', '区分音量、字幕、提示与百科的本体开关。', [
        ('弗莱彻讲完一段，你漏听了几句。下关前，你打开英文字幕，还是调大语音音量？', 'MENU PC MAPS',
         [('开字幕，想直接看他说的那一小段', 'q'), ('调大语音，想照现在的方式边玩边听', 's')]),
        ('原篇已经过了最初几关，但建造提示仍开着。你留下提示认新图标，还是先关掉让画面干净一点？', 'MENU PC',
         [('留下，再遇见没看过的东西能直接读', 'r'), ('关掉，熟练以后更爱看不被遮的地图', 'w')]),
        ('看到一个没认出的异形图标。你先去本体百科查，还是开下一关，遇到它再用检查窗看？', 'MENU CONTROLS HUD',
         [('先查百科，想早点弄清这个小图标', 'q'), ('进图再看，边玩边认识更容易记', 'w')]),
    ]),
    ('原来认识的塔还要不要再试', '用塔等级色和原版两个固定配置游戏机会作取舍。', [
        ('菜单里原有绿塔能升到黄色。你这轮先把一座升级试试，还是专开一场只用绿塔的模式？', 'CONTROLS MODES MENU',
         [('先升黄，想看这个等级的变化', 'i'), ('开绿塔模式，先把一级时能做的事摸清', 'k')]),
        ('退回上一小段后，升级图标还没点。你先看一下红塔所需的花费，还是用同样的预算再试一次上一档？', 'CONTROLS HUD',
         [('看红塔花费，想知道最高档值不值', 'q'), ('先重试上一档，这一轮还有余地没用完', 'p')]),
        ('回去做十塔限制之前，你先开练习熟悉塔的选单，还是直接开限塔关试一次？', 'MODES MENU CONTROLS',
         [('先开练习，把容易看错的按钮弄明白', 'r'), ('直接开限塔，想在规则里边试边学', 'k')]),
    ]),
    ('初代故事哪张图更深', '以原篇本作开场、冰地和结尾回忆，不借用续作角色。', [
        ('从《远古研究》到《漫长坡道》，你更记得画面里旧设施的样子，还是弗莱彻在关里说的话？', 'PC MAPS CN',
         [('旧设施，前几关每张图的轮廓都不一样', 'w'), ('他说的话，故事是靠这声音慢慢接起来的', 's')]),
        ('第一次从《Veil of Ice》接到《Cold Storage》，你更记得连续两张冰地的画面，还是自己总算推进到中段的感觉？', 'MAPS MENU',
         [('更记得冰地，前后两张各有一个很清楚的画面', 'w'), ('更记得推进，之前没有想过这么快能打到这', 'g')]),
        ('打完原篇 Last Stand，你更想再听一次结束前弗莱彻说的话，还是再看一次当时的结果？', 'MAPS PC HUD',
         [('再听故事，最后那句话要在这一关听才有意思', 's'), ('再看结果，那次终于把整轮完整走下来', 'g')]),
    ]),
    ('哪一次限制更记得住', '回忆只绿塔、万点或单核的真实实践反馈。', [
        ('打通原版万点资源挑战后，你想到的是开局拿到一笔固定资源，还是结算时居然还留了一些？', 'MODES HUD',
         [('开局那一笔，规则一变每次点菜单都得多想一下', 'r'), ('结算的余额，自己做到比本来想的多一点', 'g')]),
        ('一枚核心从黄色变回绿色的那次，你最记得松一口气，还是之后回去专门再看自己那局的做法？', 'HUD CONTROLS',
         [('松口气，当时看着那个小图标一直在等', 'a'), ('回去再看，想弄懂怎样能让它更稳地留住', 'q')]),
        ('做过只用绿塔的一局后，你更想复用那次摸出来的手感，还是继续找下一条以前没试过的限制？', 'MODES MENU',
         [('复用那一局，想知道自己还可以把它做多好', 'p'), ('找新规则，限制换一条就像换一张图', 'i')]),
    ]),
    ('回看一次自己改过的节奏', '用可核保留进度、快进和音量开关回顾游玩。', [
        ('在熟关按住快进时，你更喜欢把时间留给结算，还是在快进松开的一瞬间仔细看画面里的变化？', 'CONTROLS HUD',
         [('想快点看结果，前边那段已经记得很熟', 'g'), ('更喜欢正常速度那一小段，想看清怎么变的', 'q')]),
        ('你曾用一个旧检查点接上卡住的关。回想起来，更高兴的是不用从头玩，还是终于试出自己想改的地方？', 'CONTROLS PC',
         [('不用重打，前面一大段终于没白做', 't'), ('试出要改哪儿，下次自己就知道怎么选了', 'q')]),
        ('给初代改过独立的音乐和语音音量后，你更记得弗莱彻终于能听清，还是那段原来没留意的背景音乐？', 'MENU PC',
         [('先想起弗莱彻，之前边玩边漏听太多', 's'), ('先想起音乐，安静听一会才发现它挺好记', 'c')]),
    ]),
    ('为什么又点开旧图', '以游玩的真实动机回顾个人记录、难度和随附额外图。', [
        ('原篇通关后，你回去点开一张早期关。更像是想补那枚奖牌，还是单纯想再看看最熟悉的地方？', 'MENU MAPS ACH',
         [('想补奖牌，通关后还惦记那处没做到的事', 'b'), ('想回来看看，从那张图认出自己怎么玩起来的', 't')]),
        ('一局 Story Challenge 终于过了，你更记得克服高难度，还是发现原来的故事图换规则也很好玩？', 'MODES MENU MAPS',
         [('终于过了，好几次都停在差一点的地方', 'p'), ('换了规则的新鲜感，熟图也能再换一种玩', 'i')]),
        ('玩过随附《边陲》的 Forge 后，你更记得这组地图的不同画面，还是回原篇才发现自己想把原篇也补齐？', 'STORE BORDER BORDERMAP BORDERCN',
         [('新图画面，第一次进 Forge 时就看了挺久', 'w'), ('回原篇后的念头，想把早前留着的目标做完', 'b')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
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
            'interpretation_boundary': '按 Steam Windows《防御阵型：觉醒》初代本篇作答。随附边陲和 Steam 好友功能仅在玩过时选择。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.defense-grid-the-awakening', '防御阵型：觉醒', ['steam-18500'],
    'Steam Windows 初代本篇（public 41074）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方标题 Defense Grid: The Awakening，中文 PC 玩家用名《防御阵型：觉醒》，商品页显示 131 条简中评测。',
           '原生本体无官方中文界面；原篇 20 关，随附免费 Borderlands 仅替换。',
           '限本篇战役、单人挑战、初代利息和结算，不纳入二代、VR 或其他扩展。'),
)]
