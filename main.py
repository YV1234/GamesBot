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
client = commands.Bot(command_prefix='!', intents=d.Intents.all())

ch1 = ["Rock", "Paper", "Scissors"]
TOKEN = 'ODcxODY3MDA2Njc1MjAyMDUw.YQhjbA.QtzBTq5qlMIc_kTmY2ov94Fvpzo'


@client.event
async def on_ready():
    DiscordComponents(client)
    print(f'I am online as {client.user}')


@client.command()
async def rps(ctx, member: d.Member = None):
    if member is None or member.display_name == 'aLL iN':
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
            return ctx.author == res.user and res.channel == ctx.channel and res.message == m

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
        confirm_embed = d.Embed(
            title=f'**{ctx.author.display_name} Invited you to a Rock Paper Scissors Game**',
            description='Accept or Reject?', colour=d.Colour.blue()
        )
        m_2 = await member.send(embed=confirm_embed,
                                components=[[Button(style=4, label='✅'), Button(style=3, label='❌')]])
        m_3 = await ctx.send(f'{ctx.author.mention} Your Request Was Sent to {member.display_name}')
        def check(res):
            return member == res.user and res.message == m_2
        choose = await client.wait_for('button_click',check=check, timeout=40)
        choice = choose.component.label
        if choice == '✅':
            await m_3.edit(content=f"**{member.display_name} Accepted {ctx.author.display_name}'s Request**")
            accept = d.Embed(
                title='Accepted', description=f'Your game with {ctx.author.display_name} will start soon',
                colour=d.Colour.green()
            )
            await m_2.edit(embed=accept, components=[])
        else:
            await m_3.edit(content=f"**{member.display_name} Rejected {ctx.author.display_name}'s Request**")
            reject = d.Embed(
                title='Rejected', description=f"{ctx.author.display_name}'s Request was rejected", colour=d.Colour.red()
            )
            await m_2.edit(embed=reject, components=[])
            return
        yet = d.Embed(title=f"{ctx.author.display_name} and {member.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue())

        m = await ctx.author.send(embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

        def check(res):
            return res.channel(type) == d.DMChannel

        try:
            button_presssed = d.Embed(
                title='__**Button Successfully Pressed**__', description=f'Waiting for {member.display_name} choice',
                colour=d.Colour.blue()
            )
            button_presssed_2 = d.Embed(
                title=f'__**{ctx.author.display_name} Made His Choice!**__',
                description=f'**What do you want to choose?**', colour=d.Colour.blue()
            )

            def check(res):
                return member == res.user and res.message == m
            res = await client.wait_for("button_click",check=check, timeout=20)
            await m.edit(embed=button_presssed, components=[])
            player = res.component.label

            await m_2.edit(embed=button_presssed_2, components=[
                [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

            def check(rep):
                return member == res.user and res.message == m_2

            res_2 = await client.wait_for("button_click",check=check, timeout=20)
            comp = res_2.component.label
            lost = d.Embed(title=f"**{ctx.author.display_name}, You Lost!**",
                           description=f"**You have Lost! {member.display_name} chose {comp} and You chose {player}.**",
                           colour=d.Colour.red())
            win = d.Embed(title=f"**{ctx.author.display_name}, You Won!**",
                          description=f"**You have Won! {member.display_name} chose {comp} and You chose {player}.**",
                          colour=d.Colour.green())
            tie = d.Embed(title=f"**{ctx.author.display_name}, You Are In a Tie With {member.display_name}!**",
                          description=f"**Tie! You and {member.display_name} chose {comp}**", colour=d.Colour.blue())
            too_late = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**",
                               description=f"**Timed Out!**",
                               colour=d.Colour.red())
            lost_member = d.Embed(title=f"**{member.display_name}, You Lost!**",
                                  description=f"**You have Lost! {ctx.author.display_name} chose {player} and You chose {comp}.**",
                                  colour=d.Colour.red())
            win_member = d.Embed(title=f"**{member.display_name}, You Won!**",
                                 description=f"**You have Won! {ctx.author.display_name} chose {player} and You chose {comp}.**",
                                 colour=d.Colour.green())
            tie_member = d.Embed(title=f"**{member.display_name}, You Are In a Tie With {ctx.author.display_name}!**",
                                 description=f"**Tie! You and {member.display_name} chose {comp}**",
                                 colour=d.Colour.blue())
            too_late = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**",
                               description=f"**Timed Out!**",
                               colour=d.Colour.red())

            tie_pub = d.Embed(title=f"**{ctx.author.display_name} And {member.display_name} Are In a Tie!**",
                          description=f"**Tie! {ctx.author.display_name} and {member.display_name} chose {comp}**", colour=d.Colour.blue())
            too_late_pub = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**", colour=d.Colour.red())

            if player == comp:
                await m.edit(embed=tie, components=[])
                await m_2.edit(embed=tie_member, components=[])
                await ctx.send(embed=tie_pub)
            if player == 'Rock' and comp == 'Paper':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win_member, components=[])
                win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                            description=f"**{member.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
            if player == 'Rock' and comp == 'Scissors':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost_member, components=[])
                win_pub = d.Embed(title=f"**{ctx.author.display_name} Won!**",
                            description=f"**{ctx.author.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
            if player == 'Paper' and comp == 'Scissors':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win_member, components=[])
                win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                            description=f"**{member.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
            if player == 'Paper' and comp == 'Rock':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost_member, components=[])
                win_pub = d.Embed(title=f"**{ctx.author.display_name} Won!**",
                            description=f"**{ctx.author.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
            if player == 'Scissors' and comp == 'Rock':
                await m.edit(embed=lost, components=[])
                await m_2.edit(embed=win_member, components=[])
                win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                            description=f"**{member.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
            if player == 'Scissors' and comp == 'Paper':
                await m.edit(embed=win, components=[])
                await m_2.edit(embed=lost_member, components=[])
                win_pub = d.Embed(title=f"**{ctx.author.display_name} Won!**",
                            description=f"**{ctx.author.display_name} Won! {ctx.author.display_name} chose {player} and {member.display_name} chose {comp}.**",
                            colour=d.Colour.green())
                await ctx.send(embed=win_pub)
        except:
            pass


client.run(TOKEN)
