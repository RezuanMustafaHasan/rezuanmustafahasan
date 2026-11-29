# <img src="./assets/cover.svg" width="900" alt="Rezuan Mustafa Hasan · Bangla language models and software engineering · Khulna, Bangladesh">

<p>
  <a href="./assets/Rezuan-Mustafa-Hasan-CV.pdf"><img src="./assets/cv-link.svg" alt="Read my CV (PDF)"></a>
  <a href="mailto:hasanideal2002@gmail.com"><img src="./assets/email-link.svg" alt="Email me"></a>
  <a href="https://github.com/RezuanMustafaHasan?tab=repositories"><img src="./assets/code-link.svg" alt="Browse my repositories"></a>
</p>

I’m a computer science and engineering undergraduate at **Khulna University of Engineering & Technology (KUET)**. I work on how language models write Bangla, from placing a single question mark to comparing two answers to the same prompt. I also build software for the web and iOS.

I’m looking for **PhD opportunities in NLP and machine learning** and **software engineering roles**.

[Research](#research) · [Selected software](#selected-software) · [Technical skills](#technical-skills) · [Education and awards](#education-and-awards) · [GitHub activity](#github-activity)

## Research

### Islands of Reach

*Camera-ready manuscript · ICCIT 2026*

What happens to a forum post when two servers lose their direct connection? My co-authors and I tested this in **Jagoo Bahee**, a federated forum. On a single-host Docker testbed, all 20 posts arrived in each routing condition. Median delivery took **735 ms** on the direct route and **1,732 ms** through a relay.

[*Islands of Reach: A Censorship-Resistant Federated Forum for National Internet Blackouts* (PDF)](https://github.com/tasmirz/jagoo-bahee/blob/458ac40bb96390a545f517416fd7eccf8f105868/output/pdf/2056.pdf) · [Source code](https://github.com/tasmirz/jagoo-bahee)  
Tasmir Hossain Zihad, Sarwad Hasan Siddiqui, and **Rezuan Mustafa Hasan**

### Where does the punctuation go?

[![Illustrated Bangla exchange. “কেমন আছ?” asks “How are you?” and “ভালো আছি।” answers “I’m well.”](./assets/bangla-punctuation.svg)](https://github.com/RezuanMustafaHasan/BERT-BiLSTM-PucntuationRestoration)

I fine-tuned **BanglaBERT** to predict punctuation in the gaps between words. To compare it with a **fastText–BiLSTM** baseline, I used the same decoder for both models. BanglaBERT reached **68.58% validation macro-F1**, up from **50.32%** with the baseline. [Training code and evaluation](https://github.com/RezuanMustafaHasan/BERT-BiLSTM-PucntuationRestoration)

<details>
<summary>How often did an entire sentence match?</summary>

BanglaBERT placed every mark correctly in **83.74%** of validation sentences. The baseline did so in **77.81%**. This measure scores the entire sentence at once. Macro-F1 gives each punctuation class equal weight.

</details>

### Which answer reads better in Bangla?

For **Shobdo**, I built a workspace where reviewers rank answers without seeing the model names. I trained a QLoRA adapter with ORPO, then generated paired responses from the base and adapted models on **100 held-out prompts** for blinded evaluation.

## Selected software

<p>
  <a href="https://github.com/RezuanMustafaHasan/Photon"><img src="./assets/photon.webp" width="250" alt="Photon, a physics tutor in Bangla and English. Open repository."></a>
  <a href="https://github.com/RezuanMustafaHasan/Bloomfolio"><img src="./assets/bloomfolio.webp" width="250" alt="Bloomfolio, a Dhaka Stock Exchange simulator. Open repository."></a>
  <a href="https://github.com/RezuanMustafaHasan/NewsBit"><img src="./assets/newsbit.webp" width="250" alt="NewsBit, a news reader for iOS. Open repository."></a>
</p>

- **Photon** retrieves the current lesson and conversation history before it answers a physics question. Students can pause a session and pick up where they left off. [Tutor and lesson engine](https://github.com/RezuanMustafaHasan/Photon)
- **Bloomfolio** matches simulated orders against one or more counterparties, checking cash and share balances before updating each portfolio. [Dashboard and matching engine](https://github.com/RezuanMustafaHasan/Bloomfolio)
- **NewsBit** lets readers save stories, discuss them in threads, and share them in messages. Firestore stores those interactions and a Spring Boot service supplies the articles. [iOS client](https://github.com/RezuanMustafaHasan/NewsBit) · [Article API](https://github.com/RezuanMustafaHasan/NewsBitAPI)

<details>
<summary>Three more builds in Java, C++, and game AI</summary>

<p>
  <a href="https://github.com/RezuanMustafaHasan/mini-marketplace"><img src="./assets/mini-marketplace.webp" width="250" alt="Mini Marketplace, transactional checkout in Java. Open repository."></a>
  <a href="https://github.com/RezuanMustafaHasan/ParcelSortingCoveyorOpenGL"><img src="./assets/parcel-sorting.webp" width="250" alt="Parcel Sorting Conveyor, a 3D simulation in C++ and OpenGL. Open repository."></a>
  <a href="https://github.com/RezuanMustafaHasan/SholoGuti"><img src="./assets/shologuti.webp" width="250" alt="SholoGuti, game-tree search for Bead 16. Open repository."></a>
</p>

- **Mini Marketplace** records each item’s purchase price and updates inventory in the same checkout transaction.
- **Parcel Sorting Conveyor** routes parcels through a shared gate. The C++ routing tests run independently of the OpenGL renderer.
- **SholoGuti** lets you compare how minimax, iterative deepening, and Monte Carlo tree search choose moves on the same Bead 16 board.

</details>

## Technical skills

| Area | Tools and methods I’ve used |
| --- | --- |
| Languages | `Python` `C++` `Java` `JavaScript` `Swift` `C` `SQL` |
| Language models & evaluation | `PyTorch` `Hugging Face Transformers` `BanglaBERT` `scikit-learn` `QLoRA` `ORPO` · sequence labeling and blinded preference ranking |
| Web & iOS | `React` `Node.js` `Express` `FastAPI` `Spring Boot` `SwiftUI` |
| Storage | `PostgreSQL` `MySQL` `MongoDB` `Cloud Firestore` |
| Testing & systems | `Playwright` `GitHub Actions` `Docker` `CMake` `OpenGL` `Flex` `Bison` |

[Browse skills by public repository and source file (CSV)](./assets/repository-skills.csv)

## Education and awards

**B.Sc. in Computer Science and Engineering, KUET** · In progress  
**3.50 / 4.00 CGPA** across 121.25 completed credits through Year 3, Term 2.

<p>
  <img src="./assets/july-hackathon.svg" width="332" alt="First runner-up, July Revolutionary Alliance Hackathon 2026, Crisis Tech Track">
  <img src="./assets/robofusion.svg" width="332" alt="First runner-up, UFTB Robofusion 1.0 Techathon">
</p>

I’ve solved **400+ algorithmic problems** in C++ across Codeforces, LeetCode, and HackerRank. Away from the keyboard, I like tech podcasts and stories about how startups got their start.

## GitHub activity

[![Weekly contributions over the last twelve complete weeks. Open my GitHub contribution calendar.](./assets/activity.svg)](https://github.com/users/RezuanMustafaHasan/contributions)

[![Photon continuous integration](https://github.com/RezuanMustafaHasan/Photon/actions/workflows/ci.yml/badge.svg)](https://github.com/RezuanMustafaHasan/Photon/actions/workflows/ci.yml) [![Bloomfolio build and market-data checks](https://github.com/RezuanMustafaHasan/Bloomfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/RezuanMustafaHasan/Bloomfolio/actions/workflows/checks.yml)

---

Have a Bangla NLP research question or a software engineering opening? You can reach me at **[hasanideal2002@gmail.com](mailto:hasanideal2002@gmail.com)**.
