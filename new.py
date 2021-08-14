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

client = commands.Bot(command_prefix='!', intents=d.Intents.all())

ch1 = ["Rock", "Paper", "Scissors"]
TOKEN = 'ODcxODY3MDA2Njc1MjAyMDUw.YQhjbA.QtzBTq5qlMIc_kTmY2ov94Fvpzo'


@client.event
async def on_ready():
    DiscordComponents(client)
    print(f'I am online as {client.user}')


@client.command(aliases=['Rps', 'RPS', "רפד"])
async def rps(ctx, member: d.Member = None, member_2: d.Member = None):
    if ctx.channel.type is d.ChannelType.private:
        await ctx.channel.send('●────────────────────────────●',
                               embed=d.Embed(title='**Error**', description=f"**{ctx.author.mention} You Can Use "
                                                                            f"Commands Only In a Server.**",
                                             colour=d.Colour.red()))
        return
    if member == member_2 and member != None:
        await ctx.send("**Please Enter 2 different members.**")
        return
    if member == ctx.author and member_2 is None:
        await ctx.send(f"**You can't play with yourself {ctx.author.mention}!**")
        return
    if member is None or member.name == '𝙍𝙥𝙎':
        comp = random.choice(ch1)
        yet = d.Embed(title=f"{ctx.author.display_name}'s Rock Paper Scissors Game!",
                      description=f"**You haven't clicked on any button yet!**", colour=d.Colour.blue(),
                      timestamp=datetime.datetime.utcnow())
        lost = d.Embed(title=f"**{ctx.author.display_name}, You Lost!**",
                       description=f"**You have Lost! {client.user.name} chose {comp}.**", colour=d.Colour.red(),
                       timestamp=datetime.datetime.utcnow())
        win = d.Embed(title=f"**{ctx.author.display_name}, You Won!**",
                      description=f"**You have Won! {client.user.name} chose {comp}.**", colour=d.Colour.green(),
                      timestamp=datetime.datetime.utcnow())
        tie = d.Embed(title=f"**{ctx.author.display_name}, You Are In a Tie With The bot!**",
                      description=f"**Tie! You and {client.user.name} chose {comp}**", colour=d.Colour.blue(),
                      timestamp=datetime.datetime.utcnow())
        too_late = d.Embed(title=f"**{ctx.author.display_name}, You didn't click on time!**",
                           description=f"**Timed Out!**",
                           colour=d.Colour.red(),
                           timestamp=datetime.datetime.utcnow())
        yet.set_thumbnail(url=client.user.avatar_url)
        lost.set_thumbnail(url=client.user.avatar_url)
        win.set_thumbnail(url=client.user.avatar_url)
        tie.set_thumbnail(url=client.user.avatar_url)
        too_late.set_thumbnail(url=client.user.avatar_url)
        yet.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        lost.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        win.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        tie.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        too_late.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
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
            title=f'**{ctx.author.name} Invited you to a Rock Paper Scissors Game**',
            description='Accept or Reject?', colour=d.Colour.blue()
        )
        timed_out = d.Embed(
            title='**Request Expired!**', description=f'**{ctx.author.mention} Invited You To Play A Game But '
                                                      f'It Took You Too Long To Reply.**', colour=d.Colour.red(),
                      timestamp=datetime.datetime.utcnow()
        )
        timed_out_pub = d.Embed(
            title=f"**{member.name} Didn't Reply In Time.**", colour=d.Colour.red()
        )

        yet_author = d.Embed(title=f"{ctx.author.name} And {member.name}'s Rock Paper Scissors Game!",
                             description=f"**You haven't clicked on any button yet!**", colour=d.Colour.gold(),
                      timestamp=datetime.datetime.utcnow())
        yet_member = d.Embed(title=f"{member.name} And {ctx.author.name}'s Rock Paper Scissors Game!",
                             description=f"**You haven't clicked on any button yet!**", colour=d.Colour.gold(),
                      timestamp=datetime.datetime.utcnow())
        yet_author.set_thumbnail(url=client.user.avatar_url)
        yet_member.set_thumbnail(url=client.user.avatar_url)
        timed_out.set_thumbnail(url=client.user.avatar_url)
        timed_out.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        yet_member.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        yet_author.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        m_2 = await member.send('●────────────────────────────●', embed=confirm_embed,
                                components=[[Button(style=4, label='✅'), Button(style=3, label='❌')]])
        await ctx.send(embed=d.Embed(title=f'{ctx.author.name} Your Request Was Sent to {member.display_name}',
                                     colour=d.Colour.gold()))

        def check(res):
            return res.message == m_2

        try:
            res = await client.wait_for('button_click', check=check, timeout=60)
            choice = res.component.label
            if choice == '✅':
                accept = d.Embed(
                    title=f"You Accepted {ctx.author.name}'s Match Offer",
                    description='**The Game Will Start Soon**', colour=d.Colour.green()
                )
                await m_2.edit(embed=accept, components=[])
                await ctx.send(embed=d.Embed(title=f"**{member.name} Accepted {ctx.author.name}'s Match Offer**",
                                             colour=d.Colour.green()))
            else:
                reject = d.Embed(title=f"**You Rejected {ctx.author.name} Match Offer**",
                                 colour=d.Colour.red())
                await m_2.edit(embed=reject, components=[])
                await ctx.send(embed=d.Embed(title=f"**{member.name} Rejected {ctx.author.name}'s Match Offer**",
                                             colour=d.Colour.red()))
                return
        except asyncio.TimeoutError:
            await m_2.edit(embed=timed_out, components=[])
            await ctx.send(embed=timed_out_pub)
            return

        await m_2.delete()
        m_2 = await member.send('●────────────────────────────●', embed=yet_member, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])
        m_3 = await ctx.author.send('●────────────────────────────●', embed=yet_author, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])

        author_pressed = d.Embed(title="**Button Pressed**", colour=d.Colour.gold(),
                                 description=f"**Waiting For {member.mention}'s Choice.**")
        member_pressed = d.Embed(title="**Button Pressed**", colour=d.Colour.gold(),
                                 description=f"**Waiting For {ctx.author.mention}'s Choice.**")
        a = 0
        author_choice = ''
        member_choice = ''
        while a != 2:
            def check(rep):
                return rep.message == m_2 or rep.message == m_3

            try:
                choice = await client.wait_for("button_click", check=check, timeout=30)

            except asyncio.TimeoutError:
                if author_choice == '' and member_choice == '':
                    timed_out = d.Embed(title=f"{ctx.author.name} And {member.name} Didn't Click In Time",
                                        colour=d.Colour.red())
                    timed_out_members = d.Embed(title="**You Both Didn't Click In Time.**", colour=d.Colour.red())
                    await m_2.edit(embed=timed_out_members, components=[])
                    await m_3.edit(embed=timed_out_members, components=[])
                    await ctx.send(embed=timed_out)
                    return
                elif author_choice == '' and member_choice != '':
                    timed_out = d.Embed(title=f"{ctx.author.name} Didn't Click In Time, {member.name} Wins The Match.",
                                        colour=d.Colour.dark_blue())
                    timed_out_member = d.Embed(title=f"**{ctx.author.name} Didn't Click In Time, You Won!**",
                                               colour=d.Colour.green())
                    timed_out_author = d.Embed(title="**You Lost On Time.**", colour=d.Colour.red())
                    await m_2.edit(embed=timed_out_member, components=[])
                    await m_3.edit(embed=timed_out_author, components=[])
                    await ctx.send(embed=timed_out)
                    return
                elif author_choice != '' and member_choice == '':
                    timed_out = d.Embed(title=f"{member.name} Didn't Click In Time, {ctx.author.name} Wins The Match.",
                                        colour=d.Colour.dark_blue())
                    timed_out_author = d.Embed(title=f"**{member.name} Didn't Click In Time, You Won!**",
                                               colour=d.Colour.green())
                    timed_out_member = d.Embed(title="**You Lost On Time.**", colour=d.Colour.red())
                    await m_2.edit(embed=timed_out_member, components=[])
                    await m_3.edit(embed=timed_out_author, components=[])
                    await ctx.send(embed=timed_out)
                    return
            if choice.user == ctx.author:
                author_choice = choice.component.label
                author_pressed.set_thumbnail(url=client.user.avatar_url)
                author_pressed.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
                await m_3.edit(embed=author_pressed, components=[])
                a += 1
            else:
                member_choice = choice.component.label
                member_pressed.set_thumbnail(url=client.user.avatar_url)
                member_pressed.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
                await m_2.edit(embed=member_pressed, components=[])
                a += 1
        tie_pub = d.Embed(title=f'**{ctx.author.name} and {member.name} Are In a Tie!**',
                          description=f'**They Both Chose {member_choice}.**', colour=d.Colour.gold(),
                      timestamp=datetime.datetime.utcnow())
        win_author_pub = d.Embed(title=f"**{ctx.author.name} Won!**",
                                 description=f"**{ctx.author.name} Chose {author_choice} and {member.name} Chose {member_choice}.**",
                                 colour=d.Colour.green(),
                      timestamp=datetime.datetime.utcnow())
        win_member_pub = d.Embed(title=f"**{member.name} Won!**",
                                 description=f"**{member.name} Chose {member_choice} And {ctx.author.name} Chose {author_choice}.**",
                                 colour=d.Colour.green(),
                      timestamp=datetime.datetime.utcnow())
        win_author = d.Embed(title='**You Won!**', description=f'**{member.name} Chose {member_choice}**',
                             colour=d.Colour.green(),
                      timestamp=datetime.datetime.utcnow())
        win_member = d.Embed(title='**You Won!**', description=f'**{ctx.author.name} Chose {author_choice}**',
                             colour=d.Colour.green(),
                      timestamp=datetime.datetime.utcnow())
        lost_author = d.Embed(title='**You Lost.**', description=f'**{member.name} Chose {member_choice}**',
                              colour=d.Colour.red(),
                      timestamp=datetime.datetime.utcnow())
        lost_member = d.Embed(title='**You Lost.**', description=f'**{ctx.author.name} Chose {author_choice}**',
                              colour=d.Colour.red(),
                      timestamp=datetime.datetime.utcnow())

        tie_member = d.Embed(title=f"**You And {ctx.author.name} Are In A Tie!**",
                             description=f'**You And {ctx.author.name} Chose {member_choice}.**',
                             colour=d.Colour.gold(),
                      timestamp=datetime.datetime.utcnow())
        tie_author = d.Embed(title=f"**You And {member.name} Are In A Tie!**",
                             description=f'**You And {member.name} Chose {member_choice}.**', colour=d.Colour.gold(),
                      timestamp=datetime.datetime.utcnow())

        tie_author.set_thumbnail(url=client.user.avatar_url)
        tie_member.set_thumbnail(url=client.user.avatar_url)
        tie_pub.set_thumbnail(url=client.user.avatar_url)
        win_member.set_thumbnail(url=client.user.avatar_url)
        win_author.set_thumbnail(url=client.user.avatar_url)
        win_member_pub.set_thumbnail(url=client.user.avatar_url)
        win_author_pub.set_thumbnail(url=client.user.avatar_url)
        lost_member.set_thumbnail(url=client.user.avatar_url)
        lost_author.set_thumbnail(url=client.user.avatar_url)
        win_member.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        win_author.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        win_author_pub.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        win_member_pub.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        tie_pub.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        tie_member.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        tie_author.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        lost_member.set_footer(text=client.user.name, icon_url=client.user.avatar_url)
        lost_author.set_footer(text=client.user.name, icon_url=client.user.avatar_url)


        if member_choice == author_choice:
            await ctx.send(embed=tie_pub)
            await m_2.edit(embed=tie_member, components=[])
            await m_3.edit(embed=tie_author, components=[])
        if member_choice == 'Rock' and author_choice == 'Paper':
            await ctx.send(embed=win_member_pub)
            await m_2.edit(embed=win_member, components=[])
            await m_3.edit(embed=lost_author, components=[])
        if member_choice == 'Rock' and author_choice == 'Scissors':
            await ctx.send(embed=win_author_pub)
            await m_2.edit(embed=lost_member, components=[])
            await m_3.edit(embed=win_author, components=[])
        if member_choice == 'Paper' and author_choice == 'Rock':
            await ctx.send(embed=win_member_pub)
            await m_2.edit(embed=win_member, components=[])
            await m_3.edit(embed=lost_author, components=[])
        if member_choice == 'Paper' and author_choice == 'Scissors':
            await ctx.send(embed=win_author_pub)
            await m_2.edit(embed=lost_member, components=[])
            await m_3.edit(embed=win_author, components=[])
        if member_choice == "Scissors" and author_choice == "Rock":
            await ctx.send(embed=win_author_pub)
            await m_2.edit(embed=lost_member, components=[])
            await m_3.edit(embed=win_author, components=[])
        if member == "Scissors" and author_choice == "Paper":
            await ctx.send(embed=win_member_pub)
            await m_2.edit(embed=win_member, components=[])
            await m_3.edit(embed=lost_author, components=[])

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
        m_2 = await member.send('●────────────────────────────●', embed=confirm_embed_2,
                                components=[[Button(style=4, label='✅'), Button(style=3, label='❌')]])
        m_4 = await member_2.send('●────────────────────────────●', embed=confirm_embed,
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
        m_2 = await member.send('●────────────────────────────●', embed=yet, components=[
            [Button(style=1, label='Rock'), Button(style=3, label='Paper'), Button(style=4, label='Scissors')]])
        m_4 = await member_2.send('●────────────────────────────●', embed=yet, components=[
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


@rps.error
async def example_error(ctx, error: commands.CommandError):
    if isinstance(error, commands.UserInputError):
        try_again = d.Embed(title='**Try Again**',
                            description=f'**{ctx.author.mention} There Are Three Ways To Use This Command**\n●────────────────────────────●\n',
                            colour=d.Colour.red())
        try_again.add_field(name='1. `!rps`', value='**This Command Is Being Used For A Game With The Bot.**',
                            inline=False)
        try_again.add_field(name='2. `!rps <member>`',
                            value='**This Command Is Being Used To Invite Another Member To A Game.**', inline=False)
        try_again.add_field(name='3. `!rps <member> [member_2]`',
                            value='**This Command Is Being Used To Host A Game Between Two '
                                  'Members.\n**', inline=False)
        if ctx.channel.type is d.ChannelType.private:
            await ctx.send('●────────────────────────────●', embed=try_again)
        else:
            await ctx.send(embed=try_again)


client.remove_command("help")


@client.command()
async def help(ctx):
    help = d.Embed(title='**𝙍𝙥𝙎 | Commands**',
                   description=f'**[Invite me](https://discord.com/api/oauth2/authorize?client_id=871867006675202050&permissions=8&scope=bot) | Donate | [Vote me]'
                               f'(https://top.gg/bot/871867006675202050)**\n\n'
                               '**For More Info About The Commands Click One Of The Categories.**',
                   colour=d.Colour.dark_grey())
    help.set_thumbnail(
        url="https://cdn.discordapp.com/avatars/871867006675202050/7a5a5061547ad89cdeda451f044fdd56.webp?size=512")
    help.set_footer(text="Saw a bug? Report it with !report-bug <bug_info>")
    await ctx.send(embed=help, components=[Select(placeholder="Categories", options=
    [
        SelectOption(
            label="Offline Rps",
            value='hey',
            description="How To Play With The Bot", emoji="🤖"
        ),
        SelectOption(
            label="Invite A Friend",
            value='hey_2',
            description="How To Invite A Friend To A Game", emoji="👦🏻"
        ),
        SelectOption(
            label="Host A Match",
            value='hey_3',
            description="How To Host A Match Between 2 Members", emoji="🆚"
        ),
    ])])

    offline = d.Embed(title="**Offline Rps**", description="**In order to play an offline game against the bot, "
                                                           "you need to type:** `!rps`",
                      colour=d.Colour.dark_grey(), timestamp=datetime.datetime.utcnow())
    offline.set_thumbnail(url="https://cdn.discordapp.com/avatars/871867006675202050/7a5a5061547ad89cdeda451f044fdd56.webp?size=512")

    while True:
        try:
            event = await client.wait_for("select_option")
            category = event.component[0].label
            if category == 'Offline Rps':
                await event.respond(
                    type=InteractionType.ChannelMessageWithSource,
                    ephemeral=True,
                    embed=offline
                )
        except:
            pass


client.run(TOKEN)
