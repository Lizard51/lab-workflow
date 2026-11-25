# Установка / Installation

Скопируйте целиком папку [`skills/lab-workflow/`](../skills/lab-workflow/) в `.agents/skills/` нужного проекта или в пользовательскую папку `~/.agents/skills/`. Справочники и метаданные расположены рядом с `SKILL.md`. Если навык уже установлен, сначала сравните версии и обновите его в прежнем месте.

Copy the whole [`skills/lab-workflow/`](../skills/lab-workflow/) folder to the target project's `.agents/skills/` or your user-level `~/.agents/skills/`. If the skill already exists, compare versions and update it in its original location.

## Из фиксированной версии / From a fixed version

В корне репозитория выполните / Run from this repository's root:

```sh
git archive --format=zip --output=../lab-workflow-v1.0.0.zip v1.0.0
```

Распакуйте архив и выберите папку навыка из `skills/`. / Extract the archive and use the package folder under `skills/`.

## Первый запуск / First use

Откройте Codex в нужном проекте и вызовите `$lab-workflow`. При необходимости перезапустите Codex, чтобы обновить список навыков. / Open Codex in the target project and invoke `$lab-workflow`. Restart Codex if the skill list needs refreshing.

[Документация Codex / Codex documentation](https://learn.chatgpt.com/docs/build-skills)
