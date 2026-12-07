---
name: swimsuit-candid-skill
description: "夏季泳装自然抓拍与真实摄影 Skill（原推主 94vanAI 抓拍体系）。用于生成具有【私人相册感 × 夏季旅行感 × 亲密男友视角 × 自然抓拍感 × 真实摄影感】的高清写实泳装大片，支持单人男友视角抓拍、多人闺蜜互动、垫图保脸、以及 Universal COS 角色泳装化。"
---

# 夏季泳装自然抓拍 Skill（男友视角 / 私人相册篇）

> 体系源自 94vanAI 原创体系：**“夏季泳装 × 垫图 × Universal COS × Multi-Person 男友视角自然抓拍”**。  
> 核心彻底摒弃影楼假大空与 AI 塑料感，打造高真实度、生活化、充满夏日呼吸感的自然抓拍大片。

---

## 00｜核心任务与美学基调

生成一张具有强烈五重属性的夏季泳装照片：
1. **私人相册感**（Personal Album Aesthetic）：用手机或便携胶片机随手记录的度假回忆，杜绝刻意商业摆拍。
2. **夏季旅行感**（Summer Vacation Vibe）：强日光、海浪碎沫、细软白沙、泳池碧波、棕榈树斑驳阴影、冰饮水汽。
3. **亲密男友视角**（Intimate POV）：第一人称视角（POV），镜头高度与视线持平或微俯仰，人物与镜头有直接或半直接的亲密眼神互动、嬉笑、躲避或害羞。
4. **自然抓拍感**（Candid Shot）：动作处于进行时态（撩湿发、微屈膝踩水、单手挡镜头、咬吸管喝冰饮），捕捉毫秒级动态。
5. **真实摄影感**（Raw Authentic Photography）：拒绝 AI 假面与塑料磨皮，保留真实皮肤毛孔、细小汗毛、细微晒红、水珠流淌反光、湿发丝粘连、自然肌肉紧致感与布料拉伸微褶皱。

---

## 01｜四大核心模式规范与正向提示词公式

### 模式 1：单人男友视角抓拍（Single Intimate POV）
* **镜头感觉**：手持相机/手机 POV，距离 0.5 米 ~ 1.8 米，微浅景深。
* **正向提示词模块**：
  `POV candid shot taken by boyfriend, authentic summer snapshot, a beautiful young adult woman looking back with an affectionate smile, wet strands of hair clinging to her cheek and collarbone, water droplets glistening on sun-kissed skin, wearing a minimalist textured bikini, walking through shallow ocean waves, golden hour backlighting, 35mm lens, raw photo, unposed, natural body imperfections, film grain`

### 模式 2：多人闺蜜狂欢（Multi-Person Summer Vacation）
* **互动关系**：2~3 位年轻女性好友在海边/泳池，绝非排排坐摆拍，而是互相泼水、抢太阳镜、在浮床上大笑打闹。
* **正向提示词模块**：
  `Multi-person candid summer vacation photo, group of two cheerful young adult women laughing genuinely, splashing seawater at each other, one wearing high-waisted ribbed bikini and the other wearing sporty one-piece swimsuit, playful chaos, sun-drenched beach background, motion blur on water droplets, candid laughter, natural skin textures, Kodak Portra 400 aesthetic`

### 模式 3：垫图保真模式（Image-to-Image / Face Reference）
* 结合用户提供的面部参考图（垫图），保留原人物面部轮廓、五官特征、瞳色与发型，将其置换到夏季海岛度假场景中。
* **执行规范**：在提示词中强固面部特征与肤质一致性，垫图权重建议设置在 0.65 ~ 0.75 之间。
* **正向提示词模块**：
  `Based on the reference image, preserving exact facial identity and hairstyle, placed into a realistic summer beach setting, intimate POV candid snapshot, wearing a stylish one-piece swimsuit, skin glistening with ocean water droplets, bright natural daylight, 8k raw photography`

### 模式 4：Universal COS 角色泳装化（Universal Swimsuit COS）
* 将指定的动漫/游戏/影视角色（如蒂法、明日香、雷电将军、2B 等）在保持其**标志性发色、发型、眼眸、标志饰品锚点**的前提下，定制符合其人设的夏季泳装。
* **正向提示词模块**：
  `Universal COS candid swimsuit photography, [Character Name] from [Series], exact iconic hairstyle, hair ornaments and eye color, wearing a customized character-themed bikini, relaxing on a poolside sun lounger, holding a tropical drink, natural daylight, realistic photography, authentic cosplayer photo, unposed candid snapshot`

---

## 02｜细分元素词库（可自由组合）

### 1. 泳装款式与材质库
* **款式**：
  * `minimalist triangle bikini`（极简三角比基尼）
  * `retro high-waisted two-piece`（复古高腰分体）
  * `cross-back halter swimsuit`（挂脖交叉露背连体）
  * `sporty zip-front rash guard`（运动风前拉链冲浪长袖泳衣）
  * `french bandeau strapless bikini`（法式抹胸比基尼）
  * `deep-V ribbed one-piece`（深V罗纹连体高叉泳装）
* **材质细节**：
  * `textured ribbed fabric`（高质感罗纹针织面料）
  * `matte stretch lycra with visible stitching`（哑光高弹莱卡伴随精致车缝线）
  * `delicate ruffle trim`（微小荷叶边细节）
  * `wet fabric subtly clinging to skin`（微湿布料自然贴合肌理）

### 2. 场景与道具库
* **场景**：
  * `crystal-clear shallow turquoise sea, white sand beach`（清澈见底的绿松石海水与白沙滩）
  * `infinity pool at luxury cliffside resort`（悬崖奢华度假村的无边泳池）
  * `wooden pier bathed in late afternoon sunlight`（被午后斜阳笼罩的木质栈桥）
  * `tropical balcony overlooking palm trees and ocean`（俯瞰棕榈树与海平面的热带度假阳台）
* **生活化道具**：
  * `oversized straw hat cast with dappled shadows`（投下斑驳光影的宽檐草帽）
  * `condensation on chilled glass of soda with lime`（挂满冷凝水珠的青柠冰镇苏打水玻璃杯）
  * `translucent inflatable pool float`（半透明泳池充气浮床）
  * `tinted sunglasses resting in hair`（随手别在头顶的彩色墨镜）

### 3. 光影与物理交互库
* `golden hour warm backlighting illuminating flyaway hairs`（夕阳黄昏金色逆光穿透发梢绒毛）
* `harsh direct summer midday sunlight with crisp shadows`（夏日正午强烈直射日光与利落阴影）
* `natural water caustics reflecting on wet skin`（波光水波纹倒影在湿润皮肤上）
* `subtle natural lens flare`（轻微自然的镜头炫光）
* `beads of seawater slowly dripping from chin and collarbone`（海水小水珠顺着下巴和锁骨缓缓滑落）

---

## 03｜严苛负向排错词库 (Comprehensive Negative Prompts)

生成必须附带以下完整的负向提示词，坚决抹除一切“AI 塑料味与劣质感”：

```text
(worst quality, low quality:1.4), (plastic skin:1.3), airbrushed, over-smoothed skin, doll face, ceramic skin, fake glossy 3D render, CGI, digital illustration, anime style, drawing, cartoon, oversaturated, stiff posing, studio lighting, artificial flash, plain studio backdrop, indoor photography studio, extra fingers, missing fingers, fused digits, deformed hands, abnormal anatomy, asymmetric eyes, weird smile, bad teeth, blurry face, lowres, text, watermark, signature, logo, border, cropped, JPEG artifacts, harsh chromatic aberration
```

---

## 04｜Agent 提示词生成工作流

每当用户提出泳装相关生成需求时，按以下步骤执行：
1. **解析意图**：判断是模式 1（单人POV）、模式 2（多人）、模式 3（垫图保人）还是模式 4（角色COS）。
2. **场景/材质匹配**：调用上述词库中的具体光线、泳装款式、动作瞬间。
3. **输出标准化结果**：
   * **正向提示词（英文，逗号分隔，包含景深、光影、材质与动作）**
   * **负向提示词（英文完整排错包）**
   * **中文释义与出图参数建议（宽高比如 3:4 或 9:16，模型建议使用 Midjourney v6/v6.1、FLUX.1-Dev、即梦AI 或 SDXL）**
