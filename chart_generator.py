import matplotlib.pyplot as plt

def generate_chart(df, filename):
    plt.figure()
    df.plot(kind='bar', x=df.columns[0], y=df.columns[1])
    plt.title("Top Products")
    plt.savefig(filename)
    plt.close()