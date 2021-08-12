import components as components
import discord as d
from discord.ext import commands
import json
import os
import datetime
from discord_components import *
import asyncio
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
async def rps(ctx, member: d.Member = None, member_2: d.Member = None):
    if member == member_2 and member != None:
        await ctx.send("**Please Enter 2 different members.**")
        return
    if member == ctx.author and member_2 is None:
        await ctx.send(f"**You can't play with yourself {ctx.author.mention}!**")
        return
    if member is None or member.name == '𝙍𝙥𝙎':
        comp = random.choice(ch1)
        yet = d.Embed(title=f"{ctx.author.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue())
        lost = d.Embed(title=f"**{ctx.author.display_name}, You Lost!**",
                       description=f"**You have Lost! {client.user} chose {comp}.**", colour=d.Colour.red())
        win = d.Embed(title=f"**{ctx.author.display_name}, You Won!**",
                      description=f"**You have Won! {client.user} chose {comp}.**", colour=d.Colour.green())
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
        except asyncio.TimeoutError:
            await m.edit(embed=too_late, components=[])
            return
        try:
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
            return
        except:
            pass

    elif member is not None and member_2 is None:
        confirm_embed = d.Embed(
            title=f'**{ctx.author.display_name} Invited you to a Rock Paper Scissors Game**',
            description='Accept or Reject?', colour=d.Colour.blue()
        )
        timed_out = d.Embed(
            title='**Request Expired!**', description=f'{ctx.author.display_name} Wanted To Play A Game With You But '
                                                      f'It Took You Too Long To Answer', colour=d.Colour.dark_blue()
        )
        too_late_pub = d.Embed(title=f"**{ctx.author.display_name} didn't click on time!**",
                               colour=d.Colour.red(), description='Timed Out!')
        too_late_pub_member = d.Embed(title=f"**{member.display_name} didn't click on time!**",
                                      colour=d.Colour.red())
        member_not_reply = d.Embed(title=f"**{member.display_name} didn't make a choice in time!**",
                                   colour=d.Colour.red())
        m_2 = await member.send(embed=confirm_embed,
                                components=[[Button(style=4, label='✅'), Button(style=3, label='❌')]])
        m_3 = await ctx.send(f'{ctx.author.mention} Your Request Was Sent to {member.display_name}')

        def check(res):
            return res.message == m_2

        try:
            choose = await client.wait_for('button_click', check=check, timeout=60)
        except asyncio.TimeoutError:
            await m_2.edit(embed=timed_out, components=[])
            await ctx.author.send(f"{member.display_name} didn't answer on time.")
            await ctx.send(embed=member_not_reply)
            return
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

        try:
            button_presssed = d.Embed(
                title='__**Button Successfully Pressed**__', description=f'Waiting for {member.display_name} choice',
                colour=d.Colour.blue()
            )
            button_presssed_2 = d.Embed(
                title=f'__**{ctx.author.display_name} Made His Choice!**__',
                description=f'**What do you want to choose?**', colour=d.Colour.blue()
            )
            timed_out = d.Embed(
                title='**Match Expired**', description='It took You Too long to answer.'
            )

            def check(res):
                return res.message == m

            try:
                res = await client.wait_for("button_click", check=check, timeout=30)
            except asyncio.TimeoutError:
                await m.edit(embed=timed_out, components=[])
                await member.send(f"{ctx.author.display_name} didn't make his choice on time, You Won!")
                await ctx.send(embed=too_late_pub)
                return
            await m.edit(embed=button_presssed, components=[])
            player = res.component.label

            await m_2.edit(embed=button_presssed_2, components=[
                [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

            def check(res):
                return res.message == m_2

            try:
                res_2 = await client.wait_for("button_click", check=check, timeout=30)
            except asyncio.TimeoutError:
                await m_2.edit(embed=timed_out, components=[])
                await ctx.author.send(f"{member.display_name} didn't make his choice on time, You Won!")
                await ctx.send(embed=too_late_pub_member)
                return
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
                              description=f"**Tie! {ctx.author.display_name} and {member.display_name} chose {comp}**",
                              colour=d.Colour.blue())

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
                return
        except:
            pass
    if member_2 is not None:
        confirm_embed = d.Embed(
            title=f'**{ctx.author.display_name} Invited you to a Rock Paper Scissors Game with {member.display_name}**',
            description='Accept or Reject?', colour=d.Colour.blue()
        )
        confirm_embed_2 = d.Embed(
            title=f'**{ctx.author.display_name} Invited you to a Rock Paper Scissors Game with {member_2.display_name}**',
            description='Accept or Reject?', colour=d.Colour.blue()
        )
        timed_out = d.Embed(
            title='**Request Expired!**',
            description=f'{ctx.author.display_name} Wanted You To play a Game With {member_2.display_name}'
                        f' But It Took You Too Long To Answer', colour=d.Colour.dark_blue()
        )
        too_late_pub = d.Embed(title=f"**{member_2.name} or {member.name} didn't click on time!**",
                               colour=d.Colour.red())
        too_late_pub_member = d.Embed(title=f"**{member.display_name} didn't click on time!**",
                                      colour=d.Colour.red())
        member_not_reply = d.Embed(title=f"**{member.display_name} or {member_2.display_name} didn't reply in time!**",
                                   colour=d.Colour.red())
        m_2 = await member.send(embed=confirm_embed_2,
                                components=[[Button(style=4, label='✅'), Button(style=3, label='❌')]])
        m_4 = await member_2.send(embed=confirm_embed,
                                  components=[[Button(style=4, label='✅'), Button(style=ButtonStyle.blue, label='❌')]])
        m_3 = await ctx.send(
            f'{ctx.author.mention} Your Request Was Sent to {member.display_name} and {member_2.display_name}')
        a = 0
        member_answerd = False
        member_2_answerd = False
        while a != 2:
            def check(res):
                return res.message == m_2 or res.message == m_4

            try:
                choose = await client.wait_for('button_click', check=check, timeout=60)
            except asyncio.TimeoutError:

                timed_out = d.Embed(
                    title='**Request Expired!**',
                    description=f'{ctx.author.display_name} Wanted You Play A Game With {member.display_name} But '
                                f"One of You Didn't Answer In Time", colour=d.Colour.dark_blue()
                )
                await m_4.edit(embed=timed_out, components=[])
                timed_out = d.Embed(
                    title='**Request Expired!**',
                    description=f'{ctx.author.display_name} Wanted You Play A Game With {member_2.display_name} But '
                                f"One of You Didn't Answer In Time", colour=d.Colour.dark_blue()
                )
                await m_2.edit(embed=timed_out, components=[])
                await ctx.send(embed=member_not_reply)
                return

            choice = choose.component.label
            if choice == '✅':

                accept = d.Embed(
                    title='Accepted', description=f'Your game with {member.display_name} will start soon',
                    colour=d.Colour.green()
                )
                if choose.user == member:
                    accept = d.Embed(
                        title='Accepted', description=f'Your game with {member_2.display_name} will start soon',
                        colour=d.Colour.green()
                    )
                    await m_2.edit(embed=accept, components=[])
                    await ctx.send(content=f"**{member.display_name} Accepted {ctx.author.display_name}'s Request**")
                    member_answerd = True
                else:
                    accept = d.Embed(
                        title='Accepted', description=f'Your game with {member.display_name} will start soon',
                        colour=d.Colour.green()
                    )
                    await m_4.edit(embed=accept, components=[])
                    await ctx.send(f"**{member_2.display_name} Accepted {ctx.author.display_name}'s Request**")
                    member_2_answerd = True
            else:
                if choose.user == member:
                    await ctx.send(f"**{member.display_name} Rejected {ctx.author.display_name}'s Request**")
                    reject = d.Embed(
                        title='Rejected', description=f"{ctx.author.display_name}'s Request was rejected",
                        colour=d.Colour.red()
                    )
                    await m_2.edit(embed=reject, components=[])
                    reject = d.Embed(
                        title='Rejected',
                        description=f"{member.display_name} Rejected {ctx.author.display_name}'s Request",
                        colour=d.Colour.red()
                    )
                    await m_4.edit(embed=reject, components=[])
                    return
                else:
                    await ctx.send(f"**{member_2.display_name} Rejected {ctx.author.display_name}'s Request**")
                    reject = d.Embed(
                        title='Rejected', description=f"{ctx.author.display_name}'s Request was rejected",
                        colour=d.Colour.red()
                    )
                    await m_4.edit(embed=reject, components=[])
                    reject = d.Embed(
                        title='Rejected',
                        description=f"{member_2.display_name} Rejected {ctx.author.display_name}'s Request",
                        colour=d.Colour.red()
                    )
                    await m_2.edit(embed=reject, components=[])
                    return
            a += 1
        yet = d.Embed(title=f"{member_2.display_name} and {member.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue())
        b = 0
        await m_2.delete()
        await m_4.delete()
        m_2 = await member.send(embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])
        m_4 = await member_2.send(embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])
        comp = ''
        player = ''
        member_press = False
        member_2_press = False
        while member_press is False or member_2_press is False:
            try:
                def check(rep):
                    return rep.message == m_2 and rep.user == member or rep.message == m_4 and rep.user == member_2

                res = await client.wait_for('button_click', check=check, timeout=30)
                button_presssed = d.Embed(
                    title='__**Button Successfully Pressed**__',
                    description=f'Waiting for {member.display_name} choice',
                    colour=d.Colour.blue()
                )
                button_presssed_2 = d.Embed(
                    title='__**Button Successfully Pressed**__',
                    description=f'Waiting for {member_2.display_name} choice',
                    colour=d.Colour.blue()
                )
                timed_out = d.Embed(
                    title='**Match Expired**', description='It took One Of You Too long to answer.'
                )

                try:
                    if res.user == member:
                        comp = res.component.label
                        await m_2.edit(embed=button_presssed_2, components=[])
                        member_press = True
                    else:
                        player = res.component.label
                        await m_4.edit(embed=button_presssed, components=[])
                        member_2_press = True
                except asyncio.TimeoutError:
                    pass

            except asyncio.TimeoutError:
                if comp == '' and player == '':
                    timed_out = d.Embed(
                    title='**Match Expired**', description='It took Both Of You Too long to answer.',
                    colour=d.Colour.dark_blue()
                )
                    too_late_pub = d.Embed(title=f"**{member_2.name} and {member.name} didn't click in time!**",
                                           colour=d.Colour.red())
                    await m_2.edit(embed=timed_out, components=[])
                    await m_4.edit(embed=timed_out, components=[])
                    await ctx.send(embed=too_late_pub)
                elif comp == '' and player != '':
                    timed_out = d.Embed(
                        title='**Match Expired**', description=f'It took {member.name} Too long to answer.',
                        colour=d.Colour.dark_blue()
                    )
                    too_late_pub = d.Embed(title=f"**{member.name} didn't click in time!**",
                                           colour=d.Colour.red())
                    await m_4.edit(embed=timed_out, components=[])
                    timed_out = d.Embed(
                        title='**Match Expired**', description=f'It took You Too long to answer.',
                        colour=d.Colour.dark_blue()
                    )
                    await m_2.edit(embed=timed_out, components=[])
                    await ctx.send(embed=too_late_pub)
                elif comp != '' and player == '':
                    timed_out = d.Embed(
                        title='**Match Expired**', description=f'It took {member_2.name} Too long to answer.',
                        colour=d.Colour.dark_blue()
                    )
                    too_late_pub = d.Embed(title=f"**{member_2.name} didn't click in time!**",
                                           colour=d.Colour.red())
                    await m_2.edit(embed=timed_out, components=[])
                    timed_out = d.Embed(
                        title='**Match Expired**', description=f'It took You Too long to answer.',
                        colour=d.Colour.dark_blue()
                    )
                    await m_4.edit(embed=timed_out, components=[])
                    await ctx.send(embed=too_late_pub)
                return

        lost = d.Embed(title=f"**{member_2.display_name}, You Lost!**",
                       description=f"**You have Lost! {member.display_name} chose {comp} and You chose {player}.**",
                       colour=d.Colour.red())
        win = d.Embed(title=f"**{member_2.display_name}, You Won!**",
                      description=f"**You have Won! {member.display_name} chose {comp} and You chose {player}.**",
                      colour=d.Colour.green())
        tie = d.Embed(title=f"**{member_2.display_name}, You Are In a Tie With {member.display_name}!**",
                      description=f"**Tie! You and {member.display_name} chose {comp}**", colour=d.Colour.blue())
        too_late = d.Embed(title=f"**{member_2.display_name}, You didn't click on time!**",
                           escription=f"**Timed Out!**",
                           colour=d.Colour.red())
        lost_member = d.Embed(title=f"**{member.display_name}, You Lost!**",
                              description=f"**You have Lost! {member_2.display_name} chose {player} and You chose {comp}.**",
                              colour=d.Colour.red())
        win_member = d.Embed(title=f"**{member.display_name}, You Won!**",
                             description=f"**You have Won! {member_2.display_name} chose {player} and You chose {comp}.**",
                             colour=d.Colour.green())
        tie_member = d.Embed(title=f"**{member.display_name}, You Are In a Tie With {member_2.display_name}!**",
                             description=f"**Tie! You and {member_2.display_name} chose {comp}**",
                             colour=d.Colour.blue())
        too_late = d.Embed(title=f"**{member.display_name}, You didn't click on time!**",
                           description=f"**Timed Out!**",
                           colour=d.Colour.red())

        tie_pub = d.Embed(title=f"**{member.display_name} And {member_2.display_name} Are In a Tie!**",
                          description=f"**Tie! {member_2.display_name} and {member.display_name} chose {comp}**",
                          colour=d.Colour.blue())

        if player == comp:
            await m_2.edit(embed=tie_member, components=[])
            await m_4.edit(embed=tie, components=[])
            await ctx.send(embed=tie_pub)
        if player == 'Rock' and comp == 'Paper':
            await m_2.edit(embed=win_member, components=[])
            await m_4.edit(embed=lost, components=[])
            win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                              description=f"**{member.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
        if player == 'Rock' and comp == 'Scissors':
            await m_4.edit(embed=win, components=[])
            await m_2.edit(embed=lost_member, components=[])
            win_pub = d.Embed(title=f"**{member_2.display_name} Won!**",
                              description=f"**{member_2.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
        if player == 'Paper' and comp == 'Scissors':
            await m_4.edit(embed=lost, components=[])
            await m_2.edit(embed=win_member, components=[])
            win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                              description=f"**{member.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
        if player == 'Paper' and comp == 'Rock':
            await m_4.edit(embed=win, components=[])
            await m_2.edit(embed=lost_member, components=[])
            win_pub = d.Embed(title=f"**{member_2.display_name} Won!**",
                              description=f"**{member_2.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
        if player == 'Scissors' and comp == 'Rock':
            await m_4.edit(embed=lost, components=[])
            await m_2.edit(embed=win_member, components=[])
            win_pub = d.Embed(title=f"**{member.display_name} Won!**",
                              description=f"**{member.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
        if player == 'Scissors' and comp == 'Paper':
            await m_4.edit(embed=win, components=[])
            await m_2.edit(embed=lost_member, components=[])
            win_pub = d.Embed(title=f"**{member_2.display_name} Won!**",
                              description=f"**{member_2.display_name} Won! {member_2.display_name} chose {player} and {member.display_name} chose {comp}.**",
                              colour=d.Colour.green())
            await ctx.send(embed=win_pub)
            return


client.run(TOKEN)
