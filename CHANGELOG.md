# Changelog / 更新紀錄

## 0.9.0-beta.26

- First public beta. See RELEASE-NOTES.md for what it does and its known limits.
- 第一個公開測試版。功能和已知限制請見 RELEASE-NOTES.md。
- Since the previous test builds: in REPORT A PROBLEM, OPEN FOLDER works before a report is saved, the headline says what really happened, and the report holds this run and the previous one.
- 和之前的測試版相比：REPORT A PROBLEM 還沒存過報告也能按 OPEN FOLDER，標題如實寫出發生了什麼，報告包含這一次和上一次的記錄。
- After you finish ahead of other riders, SAVE & RIDE ANOTHER STAGE now waits while the game finishes the race and then returns to the game's menu by itself. STOP // BACK TO SUMMARY is offered during the wait.
- 領先完賽後按 SAVE & RIDE ANOTHER STAGE，現在會等遊戲把比賽跑完，再自己回到選單。等待時可以按 STOP // BACK TO SUMMARY。
- If the game cannot go back to its menu after a ride, REPORT A PROBLEM now says so (`RETURN_TO_MENU_FAILED`). If that ride was not saved completely, that is said first.
- 騎完後如果遊戲回不了選單，REPORT A PROBLEM 現在會寫明（`RETURN_TO_MENU_FAILED`）；如果那一趟也沒有完整存好，會先說這件事。
- The first page no longer shows "Stage: UNAVAILABLE" while the game is in its menu.
- 遊戲停在選單時，第一頁不再顯示「Stage: UNAVAILABLE」。
- While Steam opens the game, the Bridge shrinks to a card at the bottom left that does not stay on top, so a window from Steam or Windows remains visible. The card stays until the game's window appears. If the game has not started after about 90 seconds, it offers RETRY, REPORT A PROBLEM and EXIT.
- Steam 開啟遊戲時，Bridge 會縮成左下角的小卡片，而且不會蓋在最上層，Steam 或 Windows 的視窗都看得到。卡片會留到遊戲視窗出現。約 90 秒後遊戲還沒開起來，可以按 RETRY、REPORT A PROBLEM 或 EXIT。
- The first time the routes are read, the card shows READING ROUTES with a percentage and a bar, then ROUTES READY.
- 第一次讀取路線時，卡片會顯示 READING ROUTES 的百分比和進度條，完成後顯示 ROUTES READY。
- Cancelling a ride that is being prepared now shows one clear card until you are back at the ride settings, and says that the game may have to finish loading first.
- 準備騎乘時按取消，現在會用一張清楚的卡片說明，直到回到騎乘設定，也會寫明遊戲可能要先載入完成。
- If the game was closed, the Bridge says so and leads you to START GAME.
- 遊戲被關閉時，Bridge 會說明，並帶你回到 START GAME。
- On the Ride Configuration page, the yellow button is START RIDE when your personal profile is already saved, so Enter starts the ride. Without a saved profile it is SAVE PERSONAL PROFILE, and it moves to START RIDE after you save.
- 騎乘設定頁：個人資料已經存好時，黃色按鈕是 START RIDE，按 Enter 就開始。還沒存過時是 SAVE PERSONAL PROFILE，存好後會移到 START RIDE。
