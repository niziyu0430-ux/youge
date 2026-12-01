from question_authoring import SIGNALS, pack


PREFIX = 'KW24810'
MANUAL = 'https://steamcdn-a.akamaihd.net/steam/apps/24810/manuals/CC3KWpcMANfinal.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'EA Steam 凯恩之怒原作商品', 'https://store.steampowered.com/app/24810/?l=schinese', 'developer', 'Windows 独立应用、凯恩故事、全球征服、六个子阵营。', '只取 App 24810。'),
    reference('BUILD', 'Windows public 17447564', 'https://steamdb.info/app/24810/depots/', 'store_build_history', '2025-02-27 正式 Steam 分支和简体中文包。', '只用正式分支和本体功能。'),
    reference('UPDATE', 'EA 2025 年 PC 工坊更新', 'https://www.ea.com/games/command-and-conquer/news/steam-workshop-support', 'developer', '《凯恩之怒》独立工坊，地图加载到可用列表。', '不依赖玩家自制关卡。'),
    reference('CAST', 'EA Windows 手册：凯恩、马西昂、亚历克莎和塔西佗', f'{MANUAL}#page=5', 'developer', '资料片关键人物、Nod 分裂、CABAL 与古物。', '不借用主篇视角。'),
    reference('UI', 'EA Windows 手册：战役侧栏及情报库', f'{MANUAL}#page=6', 'developer', '额外目标、情报、镜头书签和地图。', '只问资料片战役。'),
    reference('SETUP', 'EA Windows 手册：全球征服开局和地图说明', f'{MANUAL}#page=16', 'developer', '教程、三方、对手难度、地图颜色、资源和全局条。', '仅 PC 独有模式，不假设在线服务。'),
    reference('CITY', 'EA Windows 手册：城镇人口和基地等级', f'{MANUAL}#page=17', 'developer', '城镇方框、局势颜色、资源、三阵营经济和设施等级。', '只用地图中的虚构指标。'),
    reference('GOALS', 'EA Windows 手册：回合与独立胜利条件', f'{MANUAL}#page=18', 'developer', '全球征服回合、GDI 覆盖、Nod 局势、思金人门槛塔。', '不使用战术和固定数值。'),
    reference('SAVES', 'EA Windows 手册：自订清单和保存', f'{MANUAL}#page=19', 'developer', '编辑预设、命名、成本、格数、基地等级需求及手动存档。', '只讨论虚构编辑页面。'),
    reference('SUBS', 'EA Windows 手册：六个扩展子阵营', f'{MANUAL}#page=7', 'developer', '钢爪、ZOCOM、黑手、凯恩之印、收割者-17 与旅行者-59。', '不同系列正篇不套入。'),
    reference('PLAY', '2025 Windows 正式资料片完整三幕实况', 'https://www.youtube.com/watch?v=z76WRqh-LpY', 'firsthand_gameplay', '十三场顺序、里约、马西昂、亚历克莎与最后的塔西佗。', '用任务和真人过场。'),
    reference('WAKE', '2046 年《苏醒》原过场记录', 'https://cnc.fandom.com/wiki/Transcript:Awakening', 'firsthand_gameplay', '亚历克莎给 LEGION 看红黄蓝区地图。', '只用剧情。'),
    reference('END', '《终局》原过场记录', 'https://cnc.fandom.com/wiki/Transcript:Endgame', 'firsthand_gameplay', '亚历克莎对 LEGION 和塔西佗的戒备与第二幕结束。', '不引用代码、进攻或其他做法。'),
    reference('CUT', '凯恩之怒三幕过场与章节实录', 'https://cnc.fandom.com/wiki/Command_%26_Conquer_3%3A_Kane%27s_Wrath_cutscenes', 'firsthand_gameplay', '2034 重聚、2046 苏醒、2052 再启动与最终升华。', '沿用资料片章节。'),
]


SLOTS = [
    ('第一盘全球征服', '从 PC 独有游戏选单观察如何学习新模式。', [
        ('第一次点开全球征服。你先跑官方教程，还是直接开一局看四座基地和世界图？', 'SETUP STORE',
         [('先跑教程，想把城市方框和进度条先认清', 't'), ('直接开，想先逛逛世界图再理解按钮', 'w')]),
        ('熟悉全球征服后重开，你改电脑难度，还是保留难度换一个阵营看经济？', 'SETUP CITY',
         [('改难度，拿同阵营试试看新条件', 'k'), ('换阵营，想了解城市收入会怎么变', 'i')]),
        ('开局图标把 GDI、Nod、思金人分成金红紫。你先按基地按钮逐个看，还是先扫一眼全球进度条？', 'SETUP GOALS',
         [('先看基地，想知道每个地方一开始有哪些东西', 'y'), ('先看进度条，想把这局最早的目标想清楚', 'q')]),
    ]),
    ('地图上哪座城先管', '使用全球模式的城镇图形、收入与基地界面。', [
        ('全球图上，一座基地附近城市框多，另一座旁边泰伯利亚更浓。你先查看哪边的收入？', 'SETUP CITY',
         [('看城市周围，想弄清每回合城镇能给多少', 'p'), ('看晶田，想知道浓绿区现在还剩多少', 'f')]),
        ('GDI 这回合够升一级基地。你先升靠人口多的城那座，还是先留给收入更少的地方？', 'CITY GOALS',
         [('升已经人多的，想把看得见的产出接上', 'y'), ('留给起步慢的，让几座基地都有发展机会', 'g')]),
        ('回看两个全球征服存档。你先开 GDI 看城市白框，还是开 Nod 看哪些城变红了？', 'CITY SETUP',
         [('看 GDI，想知道城镇规模怎样带来收入', 'y'), ('看 Nod，想弄清另一套城市颜色代表什么', 'p')]),
    ]),
    ('基地预算先付哪一项', '在虚构基地面板上比较等级和收支。', [
        ('全球征服手里的资源只够先升一座。你把旧基地冲到三级，还是先把另一座一级基地升上来？', 'CITY SETUP',
         [('先冲三级，想早点开战略建筑页', 'q'), ('先升另一座，想让大地图的几块地一起发展', 'y')]),
        ('思金人基地到了三级，门槛塔已经亮起。你这回合建塔，还是留下钱给另一个还没升上来的基地？', 'CITY GOALS',
         [('先建塔，想看本阵营终局条再动一点', 'q'), ('把钱留下，想先多一些地点能开三级菜单', 'y')]),
        ('一片绿色晶田的回合收入越来越少。你会先留钱等下轮，还是把预算移给另一个靠新晶田的基地？', 'CITY SETUP GOALS',
         [('先留钱，想看再过一轮收支会落在哪', 'f'), ('把钱移过去，想给后几轮换个收入来源', 'y')]),
    ]),
    ('三个阵营选哪个目标', '比较三个确有差异的游戏胜利条件。', [
        ('想专门跑一盘另类结局。你开 GDI 看地图覆盖，还是开思金人看门槛塔进度？', 'SETUP CITY GOALS',
         [('开 GDI，想看世界图上的覆盖环慢慢接起来', 'y'), ('开思金人，想把一座座门槛塔做成清单', 'c')]),
        ('玩过自己熟的主阵营后想换。你先看 Nod 的红色局势条，还是找思金人的三级建筑页？', 'SETUP CITY GOALS',
         [('挑 Nod，想弄清城市颜色到底怎么算进度', 'p'), ('挑思金人，想看新的建筑菜单能开出什么', 'i')]),
        ('在 Nod 存档里，进度条还差几城。你先翻世界图认还有哪些没到红色，还是先读当回合的资源变化？', 'CITY GOALS',
         [('看哪些城没变，想把差项逐个找出来', 'q'), ('看资源变化，想知道这套机制怎么反映在余额上', 'f')]),
    ]),
    ('编辑一套自己的预设', '用全球征服预设菜单与子阵营选择呈现偏好。', [
        ('预设编辑器里出现基地等级不够的提示。你先改成低级基地可用版，还是保留它等以后？', 'SAVES GOALS',
         [('改成低级版，想先把它放到现在的存档试试', 't'), ('先保留，想给成形后的基地留一套新选择', 'b')]),
        ('要保存两套自订清单。你按用途起名，还是按喜欢的子阵营给它们取名？', 'SAVES SUBS',
         [('按用途，挑下一套时一眼能分清', 'y'), ('按子阵营，想给每一套留下自己的风格', 'a')]),
        ('主菜单能挑不同阵营徽标做预设，局内只列本方。你先做眼下要用的，还是在主菜单试别派？', 'SAVES SETUP',
         [('先做现在的，拿回旧档就能玩', 'q'), ('先试别的派，想看看不同页签里都有什么', 'i')]),
    ]),
    ('资料片里的子阵营', '以资料片独有子阵营菜单而非本篇三派取舍。', [
        ('切到 GDI 的钢爪和 ZOCOM 选页。你先选延续旧机械造型的钢爪，还是看看 ZOCOM 的新菜单？', 'SUBS STORE PLAY',
         [('选钢爪，就想看看那些熟悉的机甲样子', 'a'), ('选 ZOCOM，想先摸一套以前没用的界面', 'i')]),
        ('选 Nod 子阵营时，你先选第一幕里提到的黑手，还是第三幕出现的凯恩之印？', 'CAST SUBS PLAY',
         [('选黑手，想带着马西昂那段故事去玩', 's'), ('选凯恩之印，想试最后一幕才见的新东西', 'i')]),
        ('思金人的旅行者-59和收割者-17都能选。你先看哪一套的科技页？', 'SUBS STORE',
         [('看旅行者，想看看它的特殊传送长什么样', 'w'), ('看收割者，想先看深蓝泰伯利亚相关的升级', 'p')]),
    ]),
    ('回三幕战役的时间线', '用可重玩的剧情和情报选择观察叙事、收集和习惯。', [
        ('任务记着 2034 年的里约和 2046 年的《苏醒》。想理解 LEGION，你先重看哪一段？', 'CAST PLAY WAKE',
         [('先里约，想把凯恩为什么回来弄清楚', 's'), ('先《苏醒》，亚历克莎第一次叫出这个名字更好奇', 'p')]),
        ('《塔西佗中断》结尾已经看完，你先接 2052 年苏醒，还是回档翻第二幕漏的资料？', 'PLAY CUT UI END',
         [('接苏醒，我想知道 LEGION 这次醒来先见到谁', 's'), ('回去翻，想把上一幕留下的问题补全', 'c')]),
        ('第二幕打一半要下线。你手动留档从这里接着看，还是下次从自动保存的关卡起点重来？', 'SAVES PLAY CUT',
         [('留档，想从现在这段直接接上', 'q'), ('下次重来，想从简报开始把前因再看一遍', 's')]),
    ]),
    ('换个菜单看细节', '通过工坊、镜头书签和资料片情报观察探索与创作。', [
        ('订阅的《凯恩之怒》地图已经出现在单人列表。你先用熟阵营试玩，还是和新子阵营一起试？', 'UPDATE STORE SUBS BUILD',
         [('用熟阵营，方便看出这张图自己改了什么', 'f'), ('换新子阵营，想看两个新东西能撞出什么', 'i')]),
        ('关里能留镜头书签。你记下刚过场出现的地点，还是记一座想细看的思金建筑？', 'UI PLAY SUBS',
         [('记过场地点，想看看实际地图画成什么样', 's'), ('记思金建筑，想多转几个角度看细节', 'a')]),
        ('第二幕弹出新情报，简报也还记得。你马上开情报，还是先把这段故事接完再读？', 'UI PLAY CUT',
         [('马上看，想把两处讲的事趁热对上', 'p'), ('过完再看，想把接下来的过场连着看', 's')]),
    ]),
    ('谁让你记住了第一幕', '回顾真人过场与角色关系。', [
        ('从里约到马西昂露面，你最记得凯恩回来的那一下，还是马西昂已经不再相信他的样子？', 'CAST PLAY CUT',
         [('记得凯恩，刚开局就知道他还会引出大事', 's'), ('记得马西昂，想站在他的角度看看分裂是怎么来的', 'r')]),
        ('第一幕叫《重新统一》。你更记得逐条看清哪些人分开了，还是凯恩在段落结尾的神情？', 'CAST CUT PLAY',
         [('记得谁分开了，把这些关系捋清更有意思', 'p'), ('记得凯恩，他在过场里的样子让我印象深', 's')]),
        ('再想起亚历克莎在 2046 年叫醒 LEGION，你留意的是她说话的冷静，还是身后那张三色地球图？', 'WAKE CAST',
         [('留意亚历克莎，后来看她的选择会想起这段', 's'), ('留意地图，一眼就看到过了这些年世界变了多少', 'a')]),
    ]),
    ('LEGION 到最后留下什么', '回顾非操作性的科幻叙事、遗物与时间跨度。', [
        ('第二幕看完亚历克莎终于出手后，你更想回看她对 LEGION 的顾虑，还是凯恩对它的信任？', 'END CAST CUT',
         [('看她的顾虑，前几次说话的细节有了别的意思', 'p'), ('看凯恩的信任，想知道他到底把 LEGION 当成谁', 'r')]),
        ('2052 年再次启动后，你更记得变化后的世界，还是凯恩对塔西佗一直没放下的执念？', 'CUT PLAY CAST',
         [('记得世界，隔了好几年再看同一个地方很新鲜', 'w'), ('记得执念，三幕跟着凯恩是怎么连起来的', 's')]),
        ('最后一幕塔西佗终于回到 LEGION 手里。你最想把前几幕出现的遗物线索补齐，还是停在最后的过场？', 'CUT PLAY END',
         [('补线索，想把同一个东西几次出现的原因弄清楚', 'p'), ('停在结尾，我最舍不得的是这一段的气氛', 's')]),
    ]),
    ('全球图哪处最难忘', '回顾经济地图、伸展范围和最终进度变化。', [
        ('玩完一次全球征服，你更记得 GDI 的白色城市框越来越多，还是一座座基地的覆盖圈变宽？', 'CITY GOALS',
         [('记得白框，回合过去能看到城在长大', 'g'), ('记得覆盖圈，一眼看窗里哪些地方接起来了', 'y')]),
        ('思金人盘里门槛塔一点点建成。你记得地图上每新增一个塔，还是右上角完成度第一次快满？', 'CITY GOALS SETUP',
         [('记得加塔，想在世界图上逐个认出来', 'c'), ('记得快满，最喜欢看到目标有明确进度', 'q')]),
        ('回看 Nod 全球图时，你最记得城市颜色变了，还是重新排基地后资源终于有结余？', 'CITY SETUP GOALS',
         [('记得城市颜色，整片地图一变我马上就看出来', 'a'), ('记得结余，收支终于能用来安排下轮', 'y')]),
    ]),
    ('一盘结束以后留哪份记录', '回顾保存、子阵营偏好和自订选单。', [
        ('用过预设编辑器后，你更想翻出自己命名的一套，还是回看开局名单里第一次选的子阵营？', 'SAVES SUBS',
         [('翻自己那套，名字一看就知道当时怎么想', 'b'), ('看开局名单，第一次选它完全是喜欢它的样子', 'a')]),
        ('战役和全球征服都打完一盘，重开时，你想从 LEGION 的 2034 年再走一遍，还是换派别重开世界图？', 'PLAY SETUP',
         [('重看 2034，想看看知道结局后开头有什么不同', 's'), ('换派别，想试另一个全局进度条怎么走', 'i')]),
        ('手动留了《苏醒》的档，也留了第三幕的档。回头你先留哪段给自己以后重看？', 'SAVES WAKE CUT',
         [('留第一次苏醒，我更记得亚历克莎带来的三色地图', 's'), ('留第三幕，想把 LEGION 最后拿回塔西佗的进度存好', 'c')]),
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
            'interpretation_boundary': '按 Windows Steam《凯恩之怒》独立应用的 PC 剧情、全球征服、子阵营与存档菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.command-and-conquer-3-kanes-wrath', '命令与征服3：凯恩之怒', ['steam-24810'],
    'Steam Windows 正式独立扩展（public 17447564）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 24810，2025-02-27 Windows 正式公开构建 17447564。',
           '含专属 LEGION 三幕、PC 全球征服、六个子阵营与 2025 年地图更新。',
           '不采用泰伯利亚战争本篇、Kane Edition 或主机独有的凯恩挑战。'),
)]
