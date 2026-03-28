@bot.command()
async def mult(ctx, a: float, b: float):
    resultado = a * b
    await ctx.send(f"Resultado: {resultado}")

# Divisão
@bot.command()
async def div(ctx, a: float, b: float):
    if b == 0:
        await ctx.send("Não pode dividir por zero!")
    else:
        resultado = a / b
        await ctx.send(f"Resultado: {resultado}")

# Coloque seu token aqui
bot.run("SEU_TOKEN_AQUI")
