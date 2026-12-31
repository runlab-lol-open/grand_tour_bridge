# GrandTourBridge 0.9.0-beta.26

[繁體中文](#繁體中文) | [English](#english)

## 繁體中文

第一個公開測試版。用你的智慧訓練台或功率計取代手把，騎 Steam 版《Tour de France 2025》的離線賽段。
GrandTourBridge 是免費、非官方的玩家專案，和遊戲製作者、環法自行車賽都沒有關係。你需要自己購買遊戲。

### 下載

| 檔案 | 大小 | SHA-256 |
| --- | --- | --- |
| `GrandTourBridge-Setup-0.9.0-beta.26.exe` | 14,870,662 bytes | `3b49e8df06d2a22569daa59a21a2505382641ad735d45880dbff432c335eef95` |

核對方式：在 PowerShell 執行 `Get-FileHash .\GrandTourBridge-Setup-0.9.0-beta.26.exe -Algorithm SHA256`，結果必須完全一樣。

### 你需要

- 64 位元的 Windows 10（1803 以上）或 11
- Steam 版《Tour de France 2025》
- 藍牙 FE-C、藍牙 FTMS 或 ANT+ FE-C 智慧訓練台，或藍牙功率計。ANT+ 需要 USB ANT+ 接收器和它的驅動程式

### 這個版本有什麼

- 你踩的瓦數就是車手的功率。
- 用智慧訓練台時，**sim road** 會自動讓阻力跟著坡度、路面、風和跟車變化。
- **SLOPE FEEL** 可以調整坡度的輕重（50% 到 200%）。實際感覺取決於你的訓練台。
- 自動轉向，以及可以調整的 AI 難度（計時賽除外）。
- 在山頂、衝刺點、地名和終點自動截圖。
- 每趟另外存一份給 GoldenCheetah 的檔案。
- 疊在遊戲上的 HUD：功率、速度、坡度、路線地圖和剖面圖，公制或英制。
- 訓練台斷線會自動重新連接。
- 通過終點後自動顯示騎乘摘要，每趟存成 FIT 檔。中斷的騎乘會在下次開啟時復原。
- 每個爬坡和分段都會計時並保存歷次成績，破 PB 時摘要頁顯示 **NEW BEST**（需要先建立路線檔）。
- 路線資料在你的電腦上，從你自己的遊戲讀出，安裝檔裡沒有。
- 不連上網路，不上傳任何東西。

### 安裝前請知道

- 安裝檔**沒有程式碼簽章**，Windows 可能會警告。
- 它會讀取和寫入執行中遊戲的記憶體，防毒軟體可能會警告。[使用指南](docs/guide.zh-TW.md#為什麼-windows-或防毒軟體可能會警告你)裡說明了它做什麼、不做什麼。
- **請先把遊戲準備好，再安裝。** Bridge 裝好後會自動開啟。請先自己從 Steam 進入遊戲，把 Steam 手把提醒的「未來不要為遊戲顯示此內容」打開，在遊戲裡同意授權條款，確認可以開始比賽後退出，再執行安裝程式。教學模式和用哪種手把，由你自己決定。
- 在一台全新的電腦上，從安裝一路做到騎完一趟，我們還沒有做過。

<!-- 以下和 KNOWN-LIMITS.zh-TW.md 相同，兩邊要一起改。 -->

### 已知限制

**安裝與電腦**

- 安裝檔**沒有程式碼簽章**，Windows 可能顯示「Windows 已保護您的電腦」。請先核對我們公布的 SHA-256，再按「其他資訊」和「仍要執行」。
- 需要 64 位元的 Windows 10（1803 以上）或 11。
- ANT+ 訓練台需要 ANT+ USB 接收器和它的 Windows 驅動程式，安裝檔不含這個驅動。
- 少數遊戲畫面只接受手把。沒有手把時可以用面板的螢幕手把，但要先自己安裝免費的 ViGEmBus 1.22.0 驅動，安裝檔不含它。它是另一個獨立的程式，作者已在 2023 年停止維護。
- 面板和 HUD 目前只有英文。
- 遊戲視窗很小，又放在縮放比例很高（例如 300%）的螢幕上時，配對頁的版面比例會不對。

**遊戲**

- 只支援《Tour de France 2025》Steam 版的離線單人騎乘，不支援線上或多人模式。
- 只支援我們驗證過的遊戲版本。Steam 更新遊戲後，Bridge 可能拒絕執行，直到我們發布對應版本。
- 第一次開遊戲時的語言、條款等畫面，要由你自己在遊戲裡完成。
- 計時賽不能調整 AI 難度，也不使用你的身高體重。少數單日賽同樣不使用身高體重，畫面會標示。
- **遊戲沒有開起來時：** 按 **START GAME** 約 90 秒後，左下角的卡片會寫 **THE GAME DID NOT START**，可以按 **RETRY**、**REPORT A PROBLEM** 或 **EXIT**。這張卡片、路線讀取失敗的提示，以及遊戲載入停住約 20 秒時的提示，都通過了自動測試，但還沒有在實際執行時遇到過。
- **騎乘設定頁的 Enter 鍵：** 存好個人資料後，黃色按鈕會停在 **START RIDE**，按 Enter 就開始。用 Enter 開始，以及改了數值還沒儲存時黃色停在哪裡，都通過了自動測試，還沒有實際操作確認過。用滑鼠按 **START RIDE** 一樣可以開始。
- **別的程式占用 Esc 鍵時：** 鍵盤的 **Esc** 不能暫停。請改按畫面上的 **MENU**。
- **第一次按 START RIDE 偶爾沒有開始：** 畫面會回到騎乘設定，寫著 **Ride setup cancelled**。設定都還在，再按一次 **START RIDE** 就會正常開始。修正已經準備好，會放進下一版。
- **領先完賽後要等一下：** 按 **SAVE & RIDE ANOTHER STAGE** 後，遊戲會先把其他車手的比賽跑完，再自己回到選單。我們量到約 15 到 35 秒，時間由遊戲決定，可能更久。等待時可以按 **STOP // BACK TO SUMMARY** 回到摘要。這時選擇離開，Bridge 和遊戲會等比賽跑完才關閉。
- **遊戲有時會短暫不收瓦數：** 騎乘中遊戲會偶爾停止接收功率，我們量到最長約 1.5 秒，之後自己恢復。原因還不清楚。
- Bridge 沒有正常關閉時（例如被強制結束），要重新啟動遊戲才能再騎。面板會提醒你，已經騎過的部分會保留。
- 可以選 102 個賽段。Stage 82 需要遊戲的 DLC，不在 Bridge 的賽段清單裡。

**路線資料**

- 安裝檔不含路線檔。第一次啟動時，Bridge 會從你自己的遊戲讀出，約 10 到 20 秒，只讀取、不更改遊戲檔案。
- 如果選 **NOT NOW** 或讀取失敗，就沒有路線地圖、坡度剖面和 FIT 檔裡的 GPS，也沒有山頂、衝刺點和終點的截圖。你仍然可以騎乘和記錄，sim road 仍有坡度阻力，但順逆風以 0 計算。之後可以在第一頁再選 **CREATE ROUTE FILE**，讀完直接能用，不用重開。
- FIT 檔裡的 GPS 是**虛擬位置**，不是法國的實際座標。騎乘平台會把路線畫在南太平洋。

**訓練台**

- 真實訓練台只在 **ThinkRider X703** 上測過，經由 USB ANT+ 接收器和藍牙都實際騎過。FTMS 只用我們自製的訓練台模擬器驗證過。其他廠牌的表現可能不同，陡坡尤其如此。
- **坡度的感覺取決於訓練台。** Bridge 送出遊戲裡的真實坡度，實際給多少阻力由訓練台決定。我們的 X703 在 100% 時大約只給出計算值的六到七成（最近一次騎乘約 68%；依訓練台自己回報的功率和速度推算，沒有用外部功率計核對）。覺得太輕或太重，可以調整 **SLOPE FEEL**（50% 到 200%）。
- 風和跟車的效果也取決於訓練台。X703 用 ANT+ 騎乘時，我們看不出風和跟車改變了阻力。
- 只有功率計也能騎，但沒有 sim road。藍牙功率計照標準協定支援，還沒有用真實的功率計測過。
- ANT+ 只支援 FE-C 訓練台。心率帶要用藍牙連接。
- ANT+ 搜尋偶爾會找不到訓練台：我們在 X703 上試了 75 次，有 2 次沒找到（約 3%），原因還不清楚。再搜尋一次就好。
- 手動連接裝置失敗時（例如裝置已關機），約 2 分鐘後才會顯示失敗。按 **CONNECT** 前請確認裝置開著。
- 附近同時有兩台 ANT+ 訓練台時，清單一次只列出一台。沒看到你的那台，請按 **REFRESH / RESCAN**，可能要按不只一次。
- **ANT+ 訊號中斷時：** 約 10 秒以內不會暫停；超過約 3 秒時，遊戲裡的功率會先降為 0，訊號回來後恢復。中斷約 12 秒時，有時會自動重連一次再繼續。訓練台真的斷電時，約 14 秒後暫停，重新連上後自動繼續。
- **藍牙斷線時：** Windows 一回報斷線就會暫停，重新連上後自動繼續。
- **暫停後踏頻可能暫時是 0：** 暫停一段時間後，X703 會把踏頻回報成 0，我們看到約 15 秒後恢復。這不是斷線，繼續踩就好。
- 使用 FTMS 的 sim road 時，如果一個阻力指令逾時，阻力會停止，畫面顯示 **SIM ROAD STOPPED**。暫停再繼續就會恢復。

**紀錄**

- 路段成績不計入中途暫停過的路段，所以騎乘中暫停一次，就沒有整站的路段成績。騎乘紀錄本身不受影響。
- 連續不暫停騎超過 2 小時後，自動轉向的逐秒診斷紀錄會停止。轉向和騎乘紀錄都不受影響。

**授權**

- 讀取路線的小程式 `tdf_route_extract.exe` 是另一個獨立程式，採用 GPL-3.0 以上授權，原始碼和安裝檔放在同一個 Release 頁面：`GrandTourBridge-0.9.0-beta.26-route-reader-source.zip`。

## English

First public beta. Ride the offline stages of *Tour de France 2025* (Steam) with your smart trainer or power meter instead of a gamepad.
GrandTourBridge is a free, unofficial fan project with no connection to the makers of the game or to the Tour de France. You need your own copy of the game.

### Download

| File | Size | SHA-256 |
| --- | --- | --- |
| `GrandTourBridge-Setup-0.9.0-beta.26.exe` | 14,870,662 bytes | `3b49e8df06d2a22569daa59a21a2505382641ad735d45880dbff432c335eef95` |

To check it, run `Get-FileHash .\GrandTourBridge-Setup-0.9.0-beta.26.exe -Algorithm SHA256` in PowerShell. The value must match exactly.

### What you need

- 64-bit Windows 10 (version 1803 or later) or Windows 11
- *Tour de France 2025* on Steam
- A Bluetooth FE-C, Bluetooth FTMS or ANT+ FE-C smart trainer, or a Bluetooth power meter. ANT+ needs a USB ANT+ stick and its driver

### What this version does

- The watts you pedal are your rider's power.
- With a smart trainer, **sim road** makes the resistance follow the slope, road surface, wind and drafting by itself.
- **SLOPE FEEL** makes slopes lighter or heavier (50% to 200%). How it feels depends on your trainer.
- Auto steering, and adjustable AI difficulty (except in time trials).
- Pictures taken automatically at summits, sprints, named places and the finish.
- Each ride is also saved as a file for GoldenCheetah.
- A HUD over the game: power, speed, slope, route map and profile, in metric or imperial units.
- The trainer reconnects by itself if it drops out.
- The ride summary appears by itself after the finish, and every ride is saved as a FIT file. An interrupted ride is recovered the next time you start.
- Every climb and sector is timed and kept, and the summary shows **NEW BEST** when you beat your own record (needs the route file).
- Route data is read on your PC from your own copy of the game; the installer contains none.
- It does not connect to the internet and uploads nothing.

### Before you install

- The installer is **not code-signed**, so Windows may warn you.
- It reads and writes the memory of the running game, so antivirus software may warn you. The [user guide](docs/guide.md#why-windows-or-your-antivirus-may-warn-you) explains what it does and does not do.
- **Get the game ready before you install.** The Bridge opens by itself once it is installed. First start the game from Steam yourself, turn off Steam's controller notice for it, accept the licence terms in the game, make sure you can start a race, exit, and then run the installer. The tutorial and the kind of controller are your choice.
- We have not yet gone all the way from installing to a finished ride on a clean PC.

<!-- The rest matches KNOWN-LIMITS.en.md; change both together. -->

### Known limits

**Installation and PC**

- The installer is **not code-signed**. Windows may show "Windows protected your PC". Check the SHA-256 we publish first, then choose "More info" and "Run anyway".
- You need 64-bit Windows 10 (version 1803 or later) or Windows 11.
- An ANT+ trainer needs a USB ANT+ stick and the stick's Windows driver. The installer does not include that driver.
- A few game screens only accept a controller. Without one, you can use the on-screen controller in the panel, but you first need to install the free ViGEmBus 1.22.0 driver yourself; the installer does not include it. It is a separate program, and its author stopped maintaining it in 2023.
- The panel and HUD are in English only for now.
- If the game window is very small on a screen with high display scaling (300%, for example), the pairing page has the wrong proportions.

**Game**

- Only offline, single-player rides in the Steam version of *Tour de France 2025* are supported. Online and multiplayer modes are not.
- Only the game versions we have verified are supported. After a Steam update, the Bridge may refuse to run until we release a matching version.
- The first time the game starts, you answer its language, terms and other setup screens yourself.
- Time trials do not support the AI difficulty setting and do not use your height and weight. A few one-day races do not use your height and weight either; the panel says so.
- **If the game does not start:** about 90 seconds after **START GAME**, the card at the bottom left says **THE GAME DID NOT START** and offers **RETRY**, **REPORT A PROBLEM** and **EXIT**. This card, the notice for a failed route read and the hint after about 20 seconds of stalled loading have passed automatic tests, but have not yet come up on a live PC.
- **Enter on the Ride Configuration page:** once your profile is saved, the yellow button is **START RIDE**, and Enter starts the ride. Starting with Enter, and where the yellow button is after you change a value without saving, have passed automatic tests but have not been confirmed by hand yet. Clicking **START RIDE** works as well.
- **If another program holds the Esc key,** **Esc** on the keyboard cannot pause the ride. Use the on-screen **MENU** instead.
- **The first START RIDE occasionally does not start the ride:** you are back on the ride settings page with **Ride setup cancelled**. Your settings are kept; press **START RIDE** again and the ride starts normally. A fix is prepared for the next version.
- **After finishing ahead of other riders, there is a short wait:** when you choose **SAVE & RIDE ANOTHER STAGE**, the game first finishes the race for the riders still on the road, then returns to its menu by itself. We measured about 15 to 35 seconds; the game decides how long, and it can take longer. **STOP // BACK TO SUMMARY** takes you back to the summary. If you leave during this wait, the Bridge and the game close only after the race has finished.
- **The game sometimes stops taking power for a moment:** during a ride it occasionally does not accept the power, for up to about 1.5 seconds in our measurements, and then recovers by itself. We do not know why yet.
- If the Bridge did not close normally (it was force-closed, for example), the game has to be restarted before you can ride again. The panel tells you, and what you already rode is kept.
- You can select 102 stages. Stage 82 needs a game DLC and is not in the Bridge's stage list.

**Route data**

- The installer contains no route file. On first start, the Bridge reads the routes from your own copy of the game. This takes about 10 to 20 seconds and never changes the game's files.
- If you choose **NOT NOW**, or the read fails, there is no route map, no climb profile and no GPS in the FIT file, and no pictures at summits, sprints and the finish. You can still ride and record. Sim road still follows the gradient, but headwind and tailwind count as 0. You can choose **CREATE ROUTE FILE** on the first page later; the routes are usable as soon as they are read, with no restart.
- The GPS in the FIT file is a **virtual position**, not the real place in France. Ride platforms will draw the route in the South Pacific.

**Trainers**

- The only real trainer we have tested is the **ThinkRider X703**. We have ridden it both through a USB ANT+ stick and over Bluetooth. FTMS has only been checked with a trainer emulator we built. Other brands may behave differently, especially on steep climbs.
- **How slopes feel depends on your trainer.** The Bridge sends the game's true slope, and the trainer decides how much resistance to give. At 100%, our X703 gives only about 60% to 70% of the calculated force (about 68% on the latest ride; worked out from the trainer's own power and speed, not checked with a separate power meter). If slopes feel too light or too heavy, change **SLOPE FEEL** (50% to 200%).
- The effect of wind and drafting also depends on the trainer. On the X703 over ANT+ we could not see them change the resistance.
- You can ride with only a power meter, but without sim road. Bluetooth power meters are supported through the standard protocol; we have not tested a real one yet.
- Over ANT+, only FE-C trainers are supported. Heart rate straps must connect over Bluetooth.
- An ANT+ search sometimes misses the trainer: on the X703, 2 of 75 searches did not find it (about 3%). We do not know why yet. Search again.
- If connecting a device by hand fails (it is switched off, for example), it takes about 2 minutes until the failure is shown. Make sure the device is on before you press **CONNECT**.
- With two ANT+ trainers nearby, the list shows only one at a time. If yours is not there, press **REFRESH / RESCAN**; it may take more than one try.
- **If the ANT+ signal drops:** the ride does not pause for a gap of up to about 10 seconds. After about 3 seconds the power in the game falls to 0, and it returns with the signal. After a gap of about 12 seconds, the Bridge sometimes reconnects once and then continues by itself. If the trainer really loses power, the ride pauses after about 14 seconds and continues by itself once the trainer is connected again.
- **If Bluetooth disconnects:** the ride pauses as soon as Windows reports it, and continues by itself once the trainer is connected again.
- **Cadence can read 0 after a pause:** after a pause, our X703 reported a cadence of 0 for about 15 seconds before it recovered. This is not a lost connection; keep pedalling.
- In sim road over FTMS, a resistance command that times out stops the resistance and the screen shows **SIM ROAD STOPPED**. Pause and resume to bring it back.

**Recording**

- A segment with a pause in it gets no segment result, so one pause during a ride removes the whole-stage result. The ride recording itself is not affected.
- After more than 2 hours of riding without a pause, the second-by-second diagnostic log of auto steering stops. Steering and the ride recording are not affected.

**Licence**

- The small program that reads the routes, `tdf_route_extract.exe`, is a separate program under GPL-3.0 or later. Its source code is on the same Release page as the installer: `GrandTourBridge-0.9.0-beta.26-route-reader-source.zip`.
