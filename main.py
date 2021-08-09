import components as components
import discord as d
from discord.ext import commands
import json
import os
import datetime
from discord_components import *

import random
from discord.ext.commands import has_permissions, CheckFailure
from discord.utils import get

# os.chdir(r"C:/Users/yoavv/PycharmProjects/coins_bot_discord")
client = commands.Bot(command_prefix='$', intents=d.Intents.all())

ch1 = ["Rock", "Paper", "Scissors"]
TOKEN = 'ODcxODY3MDA2Njc1MjAyMDUw.YQhjbA.QtzBTq5qlMIc_kTmY2ov94Fvpzo'


@client.event
async def on_ready():
    DiscordComponents(client)
    print(f'I am online as {client.user}')


@client.command()
async def rps(ctx, member: d.Member = None):
    if member is None:
        comp = random.choice(ch1)
        yet = d.Embed(title=f"{ctx.author.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue())
        lost = d.Embed(title=f"**{ctx.author.display_name}, You Lost!**",
                       description=f"**You have Lost  coins! {client.user} chose {comp}.**", colour=d.Colour.red())
        win = d.Embed(title=f"**{ctx.author.display_name}, You Won!**",
                      description=f"**You have Won  coins! {client.user} chose {comp}.**", colour=d.Colour.green())
        tie = d.Embed(title=f"**{ctx.author.display_name}, You Are In a Tie With The bot!**",
                      description=f"**Tie! You and {client.user} chose {comp}**", colour=d.Colour.blue())
        too_late = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**",
                           description=f"**Timed Out!**",
                           colour=d.Colour.red())
        m = await ctx.send(embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

        def check(res):
            return ctx.author == res.user and res.channel == ctx.channel

        try:
            res = await client.wait_for("button_click", check=check, timeout=60)
            player = res.component.label

            if player == comp:
                await m.edit(embed=tie, components=[])
            if player == 'Rock' and comp == 'Paper':
                await m.edit(embed=lost, components=[])
            if player == 'Rock' and comp == 'Scissors':
                await m.edit(embed=win, components=[])
            if player == 'Paper' and comp == 'Scissors':
                await m.edit(embed=lost, components=[])
            if player == 'Paper' and comp == 'Rock':
                await m.edit(embed=win, components=[])
            if player == 'Scissors' and comp == 'Rock':
                await m.edit(embed=lost, components=[])
            if player == 'Scissors' and comp == 'Paper':
                await m.edit(embed=win, components=[])
        except:
            pass

    else:
        comp = random.choice(ch1)
        yet = d.Embed(title=f"{ctx.author.display_name} and {member.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue())

        m = await ctx.author.send(embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

        def check(res):
            return res.channel(type) == d.DMChannel

        try:
            button_presssed =d.Embed(
                title='__**Button Successfully Pressed**__', description=f'Waiting for {member.display_name} choice'
            )
            res = await client.wait_for("button_click", timeout=60)
            player = res.component.label
            m.edit(embed=button_presssed)
            m_2 = await member.send(embed=yet, components=[
                [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])
            def check(rep):
                return member == rep.user and res.channel(type) == d.DMChannel

            res_2 = await client.wait_for("button_click", timeout=60)
            await m_2.edit(embed=button_presssed)
            comp = res_2.component.label
            lost = d.Embed(title=f"**{ctx.author.display_name}, You Lost!**",
                           description=f"**You have Lost  coins! {member.display_name} chose {comp}.**",
                           colour=d.Colour.red())
            win = d.Embed(title=f"**{ctx.author.display_name}, You Won!**",
                          description=f"**You have Won  coins! {member.display_name} chose {comp}.**",
                          colour=d.Colour.green())
            tie = d.Embed(title=f"**{ctx.author.display_name}, You Are In a Tie With {member.display_name}!**",
                          description=f"**Tie! You and {member.display_name} chose {comp}**", colour=d.Colour.blue())
            too_late = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**",
                               description=f"**Timed Out!**",
                               colour=d.Colour.red())
            if player == comp:
                await m.edit(embed=tie, components=[])
                await m_2.edit(embed=tie, components=[])
            if player == 'Rock' and comp == 'Paper':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win, components=[])
            if player == 'Rock' and comp == 'Scissors':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost, components=[])
            if player == 'Paper' and comp == 'Scissors':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win, components=[])
            if player == 'Paper' and comp == 'Rock':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost, components=[])
            if player == 'Scissors' and comp == 'Rock':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win, components=[])
            if player == 'Scissors' and comp == 'Paper':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost, components=[])
        except:
            pass


client.run(TOKEN)
